from config import Config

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
        
        # Aqui você poderia adicionar integração com Slack, E-mail, etc.
        # Exemplo: self.send_to_slack(self.alerts)
