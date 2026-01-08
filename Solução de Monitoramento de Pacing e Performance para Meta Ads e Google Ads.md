# Solução de Monitoramento de Pacing e Performance para Meta Ads e Google Ads

Esta solução em Python monitora o gasto de orçamento e a performance (CPA/ROAS) de campanhas no Meta Ads e Google Ads, gerando alertas proativos.

## Arquitetura

Para uma visão detalhada da arquitetura da solução, consulte o documento [architecture_design.md](/home/ubuntu/architecture_design.md).

## Pré-requisitos

*   Python 3.8+
*   Acesso às APIs do Meta Ads e Google Ads
*   Credenciais de API (tokens de acesso, IDs de cliente, etc.)

## Configuração

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/matteeussPei/pacing.git
    cd pacing
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Nota: O arquivo `requirements.txt` será criado no próximo passo.)*

4.  **Crie um arquivo `.env`:**
    Na raiz do projeto (`/home/ubuntu/pacing`), crie um arquivo chamado `.env` e adicione suas credenciais de API e limites de alerta. **NÃO COMPROMETA ESTE ARQUIVO EM REPOSITÓRIOS PÚBLICOS.**

    Exemplo de `.env`:
    ```
    # Meta Ads
    META_ACCESS_TOKEN="YOUR_META_ACCESS_TOKEN"
    META_AD_ACCOUNT_ID="act_YOUR_AD_ACCOUNT_ID"
    META_APP_ID="YOUR_META_APP_ID"
    META_APP_SECRET="YOUR_META_APP_SECRET"

    # Google Ads
    GOOGLE_ADS_DEVELOPER_TOKEN="YOUR_GOOGLE_ADS_DEVELOPER_TOKEN"
    GOOGLE_ADS_CLIENT_ID="YOUR_GOOGLE_ADS_CLIENT_ID"
    GOOGLE_ADS_CLIENT_SECRET="YOUR_GOOGLE_ADS_CLIENT_SECRET"
    GOOGLE_ADS_REFRESH_TOKEN="YOUR_GOOGLE_ADS_REFRESH_TOKEN"
    GOOGLE_ADS_CUSTOMER_ID="YOUR_GOOGLE_ADS_CUSTOMER_ID" # Formato: XXX-XXX-XXXX

    # Limites de Alerta (Opcional, valores padrão serão usados se não definidos)
    TARGET_CPA_MAX=50.0
    TARGET_ROAS_MIN=2.0
    MONTHLY_BUDGET_LIMIT=10000.0
    PACING_THRESHOLD_UNDER=0.8
    PACING_THRESHOLD_OVER=1.2
    ```

## Como Executar

Após configurar o arquivo `.env` e instalar as dependências, execute o script principal:

```bash
python main.py
```

O script coletará os dados, processará as métricas e imprimirá os alertas gerados no console.

## Testes

Para testar a funcionalidade, você pode:

*   **Verificar a saída do console:** Após a execução, observe os alertas impressos. Eles devem refletir as condições de pacing e performance de suas campanhas.
*   **Modificar os limites no `.env`:** Altere `TARGET_CPA_MAX`, `TARGET_ROAS_MIN`, etc., para simular diferentes cenários e verificar se os alertas são disparados corretamente.
*   **Simular dados (avançado):** Para testes mais controlados, você pode modificar os módulos `meta_collector.py` e `google_collector.py` para retornar dados simulados em vez de chamar as APIs reais.

## Próximos Passos e Melhorias

*   Implementar notificações via e-mail, Slack ou outros canais.
*   Adicionar persistência de dados (banco de dados) para histórico e dashboards.
*   Desenvolver uma interface de usuário para visualização e configuração.
*   Implementar detecção de entrega travada (gargalos de leilão) baseada em gasto horário.
*   Implementar testes unitários e de integração mais abrangentes.
