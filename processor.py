from datetime import datetime, timedelta
import calendar

class PacingProcessor:
    @staticmethod
    def calculate_pacing(campaign_data):
        now = datetime.now()
        day_of_month = now.day
        days_in_month = calendar.monthrange(now.year, now.month)[1]
        
        # Proporção do mês decorrida
        month_elapsed_ratio = day_of_month / days_in_month
        
        for campaign in campaign_data:
            spend = campaign['spend']
            daily_budget = campaign['daily_budget']
            
            # 1. Spend vs Meta (Pacing Mensal Estimado)
            # Se tivermos um orçamento mensal definido, usamos ele. 
            # Caso contrário, estimamos com base no orçamento diário * dias no mês.
            estimated_monthly_budget = campaign.get('monthly_budget') or (daily_budget * days_in_month)
            
            if estimated_monthly_budget > 0:
                expected_spend_to_date = estimated_monthly_budget * month_elapsed_ratio
                campaign['pacing_ratio'] = spend / expected_spend_to_date if expected_spend_to_date > 0 else 0
            else:
                campaign['pacing_ratio'] = 0

            # 2. Orçamento diário não vira entrega
            # Se o gasto de hoje for muito menor que o orçamento diário (considerando a hora do dia)
            # Como o 'spend' da API geralmente é o acumulado do mês, precisaríamos do gasto de hoje especificamente.
            # Para simplificar nesta versão, vamos focar no pacing acumulado.
            
            campaign['status'] = 'on_track'
            if campaign['pacing_ratio'] < 0.8:
                campaign['status'] = 'under_pacing'
            elif campaign['pacing_ratio'] > 1.2:
                campaign['status'] = 'over_pacing'
                
        return campaign_data

    @staticmethod
    def check_monthly_limit(total_spend, limit):
        ratio = total_spend / limit if limit > 0 else 0
        if ratio >= 0.9:
            return 'approaching_limit'
        elif ratio >= 1.0:
            return 'over_limit'
        return 'ok'

    @staticmethod
    def detect_delivery_bottleneck(hourly_data):
        """
        Detecta se o gasto parou nas últimas horas.
        hourly_data: lista de dicionários com {'hour': int, 'spend': float}
        """
        if len(hourly_data) < 3:
            return False
            
        # Ordenar por hora decrescente
        sorted_data = sorted(hourly_data, key=lambda x: x['hour'], reverse=True)
        
        # Verificar as últimas 2-3 horas
        recent_spend = sum([h['spend'] for h in sorted_data[:2]])
        
        # Se o gasto nas últimas 2 horas for zero ou insignificante
        if recent_spend < 0.01:
            return True
            
        return False
