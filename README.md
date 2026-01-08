# Monitoramento de Pacing e Performance (Meta Ads + Google Ads)

Este projeto coleta métricas de campanhas, calcula o pacing mensal e gera alertas de performance/orçamento, enviando notificações para Microsoft Teams e e-mail.

## Requisitos
- Python 3.12 (venv já configurado em `.venv`)
- Dependências em `requirements.txt`
- Credenciais das APIs (Meta Ads, Google Ads)

## Configuração
Crie um arquivo `.env` na raiz do projeto com as variáveis:

```env
# Meta Ads
META_ACCESS_TOKEN=xxxx
META_AD_ACCOUNT_ID=act_123
META_APP_ID=xxxx
META_APP_SECRET=xxxx

# Google Ads
GOOGLE_ADS_DEVELOPER_TOKEN=xxxx
GOOGLE_ADS_CLIENT_ID=xxxx
GOOGLE_ADS_CLIENT_SECRET=xxxx
GOOGLE_ADS_REFRESH_TOKEN=xxxx
GOOGLE_ADS_CUSTOMER_ID=123-456-7890

# Limiares de alerta
TARGET_CPA_MAX=50.0
TARGET_ROAS_MIN=2.0
MONTHLY_BUDGET_LIMIT=10000.0
PACING_THRESHOLD_UNDER=0.8
PACING_THRESHOLD_OVER=1.2

# Notificações — Microsoft Teams (Incoming Webhook)
TEAMS_WEBHOOK_URL=https://outlook.office.com/webhook/...
TEAMS_USE_CARD=true
TEAMS_CARD_TITLE=Alertas de Pacing e Performance
TEAMS_DASHBOARD_URL=https://seu-dashboard.exemplo.com

# Notificações — E-mail (SMTP)
EMAIL_SMTP_HOST=smtp.office365.com
EMAIL_SMTP_PORT=587
EMAIL_SMTP_USER=usuario@dominio.com
EMAIL_SMTP_PASSWORD=sua_senha
EMAIL_USE_TLS=true
EMAIL_FROM=usuario@dominio.com
EMAIL_TO=destino1@dominio.com,destino2@dominio.com
```

### Observações de envio
- Teams (texto): envia TODOS os alertas em uma mensagem simples (`text`).
- Teams (card): quando `TEAMS_USE_CARD=true`, usa o conector O365 (MessageCard) com seções por alerta e cor temática baseada na severidade. Opcionalmente inclui a ação **Abrir Dashboard** se `TEAMS_DASHBOARD_URL` for definido.
- E-mail: envia TODOS os alertas (sem filtro de severidade).
- Erros de envio são logados no console; o fluxo não é interrompido.

## Como criar um Incoming Webhook no Teams
1. No canal desejado, clique em **Conectores** (ou **Apps** → procure por **Incoming Webhook**).
2. Adicione um novo **Incoming Webhook** e copie a URL gerada.
3. Cole a URL em `TEAMS_WEBHOOK_URL` no `.env`.

## Executar
Teste rápido de alertas (usa um exemplo estático):

```powershell
& "C:/Users/Naçao digital/Desktop/Pacing/.venv/Scripts/python.exe" "C:/Users/Naçao digital/Desktop/Pacing/scripts/try_alerts.py"
```

Execução completa com coleta de APIs:

```powershell
& "C:/Users/Naçao digital/Desktop/Pacing/.venv/Scripts/python.exe" "C:/Users/Naçao digital/Desktop/Pacing/main.py"
```

## Estrutura relevante
- `alerts.py`: regras e envio de notificações (Teams/e-mail).
- `config.py`: leitura do `.env` e variáveis de limiar/notificação.
- `processor.py`: cálculo de pacing e estados (`under_pacing`, `over_pacing`).
- `main.py`: orquestração de coleta, processamento e notificação.
- `scripts/try_alerts.py`: runner de teste simples para validar alertas.

## Próximos passos sugeridos
- Templates mais ricos (Adaptive Cards no Teams).
- Retries/backoff para e-mail/Teams.
- Filtros configuráveis por severidade/canal via `.env`.
