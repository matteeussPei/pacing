from google.ads.googleads.client import GoogleAdsClient
from config import Config

class GoogleCollector:
    def __init__(self):
        credentials = {
            "developer_token": Config.GOOGLE_ADS_DEVELOPER_TOKEN,
            "refresh_token": Config.GOOGLE_ADS_REFRESH_TOKEN,
            "client_id": Config.GOOGLE_ADS_CLIENT_ID,
            "client_secret": Config.GOOGLE_ADS_CLIENT_SECRET,
            "use_proto_plus": True
        }
        self.client = GoogleAdsClient.load_from_dict(credentials)
        self.customer_id = Config.GOOGLE_ADS_CUSTOMER_ID

    def get_campaign_insights(self, hourly=False):
        ga_service = self.client.get_service("GoogleAdsService")
        
        date_filter = "segments.date DURING TODAY" if hourly else "segments.date DURING THIS_MONTH"
        hour_select = ", segments.hour" if hourly else ""
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                campaign_budget.amount_micros,
                metrics.cost_micros,
                metrics.conversions,
                metrics.conversions_value
                {hour_select}
            FROM campaign
            WHERE {date_filter}
        """
        
        search_request = self.client.get_type("SearchGoogleAdsRequest")
        search_request.customer_id = self.customer_id
        search_request.query = query
        
        results = []
        response = ga_service.search(request=search_request)
        for row in response:
            results.append({
                'platform': 'google',
                'campaign_id': str(row.campaign.id),
                'campaign_name': row.campaign.name,
                'spend': row.metrics.cost_micros / 1e6,
                'daily_budget': row.campaign_budget.amount_micros / 1e6,
                'conversions': row.metrics.conversions,
                'roas': row.metrics.conversions_value / (row.metrics.cost_micros / 1e6) if row.metrics.cost_micros > 0 else 0,
                'cpa': (row.metrics.cost_micros / 1e6) / row.metrics.conversions if row.metrics.conversions > 0 else 0
            })
        return results
