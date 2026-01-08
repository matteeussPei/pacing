# Pesquisa de APIs para Monitoramento de Ads

## Google Ads API
- **Endpoint Principal para Pacing:** `campaign_budget`
- **Métricas Chave:** `metrics.cost_micros` (spend), `metrics.conversions`, `metrics.conversions_value`.
- **Campos de Orçamento:** `campaign_budget.amount_micros` (orçamento diário).
- **GAQL Exemplo:**
  ```sql
  SELECT
    campaign.id,
    campaign.name,
    campaign_budget.amount_micros,
    metrics.cost_micros,
    metrics.conversions,
    metrics.conversions_value
  FROM campaign
  WHERE segments.date DURING LAST_30_DAYS
  ```
- **Pacing:** Comparar `metrics.cost_micros` com `campaign_budget.amount_micros` multiplicado pelo número de dias decorridos.

## Meta Ads API (Marketing API)
- **Endpoint Principal:** `/{campaign_id}/insights` ou `/{ad_account_id}/insights`
- **Métricas Chave:** `spend`, `actions`, `cost_per_action_type`, `purchase_roas`.
- **Campos de Orçamento:** `daily_budget` ou `lifetime_budget` (disponíveis no objeto `campaign` ou `adset`).
- **Níveis de Insights:** `level=campaign` ou `level=account`.
- **Exemplo de Chamada:**
  ```bash
  curl -G \
    -d "level=campaign" \
    -d "fields=name,spend,actions,cost_per_action_type,purchase_roas" \
    -d "date_preset=this_month" \
    -d "access_token=<ACCESS_TOKEN>" \
    "https://graph.facebook.com/v18.0/<AD_ACCOUNT_ID>/insights"
  ```

## Lógica de Alertas
1. **CPA/ROAS fora da faixa:** Comparar `metrics.cost_per_conversion` (Google) ou `cost_per_action_type` (Meta) com limites pré-definidos.
2. **Orçamento diário não vira entrega:** Se `spend` < `daily_budget` * 0.8 (exemplo) e o dia já está avançado.
3. **Limite mensal aproxima:** Se `total_spend_this_month` > `monthly_limit` * 0.9.
