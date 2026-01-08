from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.campaign import Campaign
from config import Config

class MetaCollector:
    def __init__(self):
        FacebookAdsApi.init(Config.META_APP_ID, Config.META_APP_SECRET, Config.META_ACCESS_TOKEN)
        self.account = AdAccount(Config.META_AD_ACCOUNT_ID)

    def get_campaign_insights(self, hourly=False):
        fields = [
            'campaign_id',
            'campaign_name',
            'spend',
            'actions',
            'cost_per_action_type',
            'purchase_roas',
        ]
        params = {
            'level': 'campaign',
            'date_preset': 'today' if hourly else 'this_month',
        }
        
        if hourly:
            params['time_increment'] = 1 # Agrupar por hora se suportado ou usar janelas menores
            
        insights = self.account.get_insights(fields=fields, params=params)
        
        # Também precisamos dos orçamentos, que estão no objeto Campaign ou AdSet
        campaigns = self.account.get_campaigns(fields=['id', 'name', 'daily_budget', 'lifetime_budget'])
        
        budget_map = {c['id']: c for c in campaigns}
        
        results = []
        for insight in insights:
            campaign_id = insight['campaign_id']
            campaign_data = budget_map.get(campaign_id, {})
            
            results.append({
                'platform': 'meta',
                'campaign_id': campaign_id,
                'campaign_name': insight['campaign_name'],
                'spend': float(insight['spend']),
                'daily_budget': float(campaign_data.get('daily_budget', 0)) / 100, # Meta retorna em centavos
                'lifetime_budget': float(campaign_data.get('lifetime_budget', 0)) / 100,
                'roas': float(insight.get('purchase_roas', [{'value': 0}])[0]['value']),
                # Adicionar lógica para extrair CPA específico se necessário
            })
        return results
