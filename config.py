import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Meta Ads Config
    META_ACCESS_TOKEN = os.getenv('META_ACCESS_TOKEN')
    META_AD_ACCOUNT_ID = os.getenv('META_AD_ACCOUNT_ID')
    META_APP_ID = os.getenv('META_APP_ID')
    META_APP_SECRET = os.getenv('META_APP_SECRET')

    # Google Ads Config
    GOOGLE_ADS_DEVELOPER_TOKEN = os.getenv('GOOGLE_ADS_DEVELOPER_TOKEN')
    GOOGLE_ADS_CLIENT_ID = os.getenv('GOOGLE_ADS_CLIENT_ID')
    GOOGLE_ADS_CLIENT_SECRET = os.getenv('GOOGLE_ADS_CLIENT_SECRET')
    GOOGLE_ADS_REFRESH_TOKEN = os.getenv('GOOGLE_ADS_REFRESH_TOKEN')
    GOOGLE_ADS_CUSTOMER_ID = os.getenv('GOOGLE_ADS_CUSTOMER_ID')

    # Alert Thresholds (Exemplos)
    TARGET_CPA_MAX = float(os.getenv('TARGET_CPA_MAX', 50.0))
    TARGET_ROAS_MIN = float(os.getenv('TARGET_ROAS_MIN', 2.0))
    MONTHLY_BUDGET_LIMIT = float(os.getenv('MONTHLY_BUDGET_LIMIT', 10000.0))
    PACING_THRESHOLD_UNDER = float(os.getenv('PACING_THRESHOLD_UNDER', 0.8))
    PACING_THRESHOLD_OVER = float(os.getenv('PACING_THRESHOLD_OVER', 1.2))

    # Notifications - Microsoft Teams (Incoming Webhook)
    TEAMS_WEBHOOK_URL = os.getenv('TEAMS_WEBHOOK_URL')
    TEAMS_USE_CARD = os.getenv('TEAMS_USE_CARD', 'true').lower() in ['1', 'true', 'yes']
    TEAMS_CARD_TITLE = os.getenv('TEAMS_CARD_TITLE', 'Alertas de Pacing e Performance')
    TEAMS_DASHBOARD_URL = os.getenv('TEAMS_DASHBOARD_URL')

    # Notifications - Email (SMTP)
    EMAIL_SMTP_HOST = os.getenv('EMAIL_SMTP_HOST')
    EMAIL_SMTP_PORT = int(os.getenv('EMAIL_SMTP_PORT', '587'))
    EMAIL_SMTP_USER = os.getenv('EMAIL_SMTP_USER')
    EMAIL_SMTP_PASSWORD = os.getenv('EMAIL_SMTP_PASSWORD')
    EMAIL_USE_TLS = os.getenv('EMAIL_USE_TLS', 'true').lower() in ['1', 'true', 'yes']
    EMAIL_FROM = os.getenv('EMAIL_FROM')
    EMAIL_TO = [e.strip() for e in os.getenv('EMAIL_TO', '').split(',') if e.strip()]
