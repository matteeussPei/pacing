from config import Config
import requests
import smtplib
from email.message import EmailMessage

class AlertSystem:
    def __init__(self):
        self.alerts = []

    def evaluate_campaign(self, campaign):
        # 1. Alerta de CPA fora da faixa
        if 'cpa' in campaign and campaign['cpa'] > Config.TARGET_CPA_MAX:
            self.alerts.append({
                'type': 'PERFORMANCE_CPA_HIGH',
                'severity': 'high',
                'message': f"Campanha {campaign['campaign_name']} ({campaign['platform']}) com CPA de R${campaign['cpa']:.2f}, acima do limite de R${Config.TARGET_CPA_MAX:.2f}."
            })

        # 2. Alerta de ROAS fora da faixa
        if 'roas' in campaign and campaign['roas'] < Config.TARGET_ROAS_MIN and campaign['roas'] > 0:
            self.alerts.append({
                'type': 'PERFORMANCE_ROAS_LOW',
                'severity': 'high',
                'message': f"Campanha {campaign['campaign_name']} ({campaign['platform']}) com ROAS de {campaign['roas']:.2f}, abaixo do mínimo de {Config.TARGET_ROAS_MIN:.2f}."
            })

        # 3. Alerta de Pacing (Under/Over)
        if campaign['status'] == 'under_pacing':
            self.alerts.append({
                'type': 'BUDGET_UNDER_PACING',
                'severity': 'medium',
                'message': f"Campanha {campaign['campaign_name']} ({campaign['platform']}) está entregando menos que o esperado ({campaign['pacing_ratio']*100:.1f}% do esperado)."
            })
        elif campaign['status'] == 'over_pacing':
            self.alerts.append({
                'type': 'BUDGET_OVER_PACING',
                'severity': 'medium',
                'message': f"Campanha {campaign['campaign_name']} ({campaign['platform']}) está gastando mais que o esperado ({campaign['pacing_ratio']*100:.1f}% do esperado)."
            })

        # 4. Alerta de Entrega Travada (Bottleneck)
        if campaign.get('delivery_bottleneck'):
            self.alerts.append({
                'type': 'DELIVERY_STUCK',
                'severity': 'critical',
                'message': f"ALERTA: A entrega da campanha {campaign['campaign_name']} ({campaign['platform']}) parece estar TRAVADA nas últimas horas."
            })

    def check_global_limits(self, total_spend):
        if total_spend >= Config.MONTHLY_BUDGET_LIMIT:
            self.alerts.append({
                'type': 'GLOBAL_BUDGET_EXCEEDED',
                'severity': 'critical',
                'message': f"Limite mensal global atingido! Gasto total: R${total_spend:.2f} / Limite: R${Config.MONTHLY_BUDGET_LIMIT:.2f}."
            })
        elif total_spend >= Config.MONTHLY_BUDGET_LIMIT * 0.9:
            self.alerts.append({
                'type': 'GLOBAL_BUDGET_APPROACHING',
                'severity': 'high',
                'message': f"Limite mensal global se aproximando (90%+). Gasto total: R${total_spend:.2f} / Limite: R${Config.MONTHLY_BUDGET_LIMIT:.2f}."
            })

    def get_alerts(self):
        return self.alerts

    def notify(self):
        if not self.alerts:
            print("Nenhum alerta gerado.")
            return

        print(f"--- {len(self.alerts)} ALERTAS GERADOS ---")
        for alert in self.alerts:
            print(f"[{alert['severity'].upper()}] {alert['type']}: {alert['message']}")

        # Envio para Microsoft Teams (se configurado)
        if Config.TEAMS_WEBHOOK_URL:
            try:
                if getattr(Config, 'TEAMS_USE_CARD', False):
                    self.send_to_teams_card(self.alerts)
                else:
                    self.send_to_teams(self.alerts)
            except Exception as e:
                print(f"Falha ao enviar alertas para Teams: {e}")

        # Envio por e-mail (se configurado) — envia todos os alertas
        if Config.EMAIL_SMTP_HOST and Config.EMAIL_FROM and Config.EMAIL_TO:
            try:
                self.send_email(self.alerts)
            except Exception as e:
                print(f"Falha ao enviar alertas por e-mail: {e}")

    def _format_alerts_text(self, alerts):
        lines = []
        for a in alerts:
            lines.append(f"- [{a['severity'].upper()}] {a['type']}: {a['message']}")
        return "\n".join(lines)

    def send_to_teams(self, alerts):
        payload = {
            "text": f"Alerta(s) de Pacing e Performance (total: {len(alerts)}):\n\n" + self._format_alerts_text(alerts)
        }
        resp = requests.post(Config.TEAMS_WEBHOOK_URL, json=payload, timeout=10)
        if resp.status_code >= 300:
            raise RuntimeError(f"Teams webhook retornou status {resp.status_code}: {resp.text}")
        print("Alertas enviados para Microsoft Teams.")

    def _compute_theme_color(self, alerts):
        severities = {a.get('severity') for a in alerts}
        if 'critical' in severities:
            return 'E81123'  # vermelho
        if 'high' in severities:
            return 'FF8C00'  # laranja
        return 'FFD700'      # amarelo

    def send_to_teams_card(self, alerts):
        # Conector O365 (MessageCard)
        theme_color = self._compute_theme_color(alerts)
        sections = []
        for a in alerts:
            sections.append({
                "activityTitle": f"[{a['severity'].upper()}] {a['type']}",
                "markdown": True,
                "text": a['message']
            })

        payload = {
            "@type": "MessageCard",
            "@context": "http://schema.org/extensions",
            "summary": f"{Config.TEAMS_CARD_TITLE} ({len(alerts)})",
            "themeColor": theme_color,
            "title": f"{Config.TEAMS_CARD_TITLE}",
            "sections": sections
        }

        # Ação opcional para abrir um dashboard
        if getattr(Config, 'TEAMS_DASHBOARD_URL', None):
            payload["potentialAction"] = [{
                "@type": "OpenUri",
                "name": "Abrir Dashboard",
                "targets": [{"os": "default", "uri": Config.TEAMS_DASHBOARD_URL}]
            }]

        resp = requests.post(Config.TEAMS_WEBHOOK_URL, json=payload, timeout=10)
        if resp.status_code >= 300:
            raise RuntimeError(f"Teams webhook retornou status {resp.status_code}: {resp.text}")
        print("Alertas enviados para Microsoft Teams (card).")

    def send_email(self, alerts):
        if not alerts:
            print("Nenhum alerta para enviar por e-mail.")
            return

        subject = f"Alertas de Pacing e Performance ({len(alerts)})"
        body = self._format_alerts_text(alerts)

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = Config.EMAIL_FROM
        msg["To"] = ", ".join(Config.EMAIL_TO)
        msg.set_content(body)

        with smtplib.SMTP(Config.EMAIL_SMTP_HOST, Config.EMAIL_SMTP_PORT, timeout=15) as server:
            if Config.EMAIL_USE_TLS:
                server.starttls()
            if Config.EMAIL_SMTP_USER and Config.EMAIL_SMTP_PASSWORD:
                server.login(Config.EMAIL_SMTP_USER, Config.EMAIL_SMTP_PASSWORD)
            server.send_message(msg)
        print("Alertas enviados por e-mail.")
