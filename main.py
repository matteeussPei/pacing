from meta_collector import MetaCollector
from google_collector import GoogleCollector
from processor import PacingProcessor
from alerts import AlertSystem
import sys

def main():
    print("Iniciando monitoramento de Pacing e Performance...")
    
    all_campaigns = []
    
    # 1. Coleta de Dados
    try:
        print("Coletando dados do Meta Ads...")
        meta = MetaCollector()
        all_campaigns.extend(meta.get_campaign_insights())
    except Exception as e:
        print(f"Erro ao coletar dados do Meta: {e}")

    try:
        print("Coletando dados do Google Ads...")
        google = GoogleCollector()
        all_campaigns.extend(google.get_campaign_insights())
    except Exception as e:
        print(f"Erro ao coletar dados do Google: {e}")

    if not all_campaigns:
        print("Nenhum dado de campanha coletado. Verifique suas credenciais.")
        return

    # 2. Processamento
    print("Processando métricas de pacing...")
    processed_data = PacingProcessor.calculate_pacing(all_campaigns)
    
    # 3. Avaliação de Alertas
    print("Avaliando regras de performance e orçamento...")
    alert_system = AlertSystem()
    total_spend = 0
    
    for campaign in processed_data:
        total_spend += campaign['spend']
        alert_system.evaluate_campaign(campaign)
    
    alert_system.check_global_limits(total_spend)
    
    # 4. Notificação
    alert_system.notify()
    
    print("Monitoramento concluído.")

if __name__ == "__main__":
    main()
