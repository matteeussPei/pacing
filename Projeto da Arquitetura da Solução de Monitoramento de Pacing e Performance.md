# Projeto da Arquitetura da Solução de Monitoramento de Pacing e Performance

## 1. Visão Geral

Esta solução visa monitorar o desempenho de campanhas no Meta Ads e Google Ads, fornecendo alertas proativos sobre pacing, orçamento e métricas de performance (CPA/ROAS). A arquitetura será modular, permitindo fácil manutenção e escalabilidade.

## 2. Componentes da Solução

A solução será composta pelos seguintes módulos principais:

*   **Módulo de Coleta de Dados (Data Collector):** Responsável por interagir com as APIs do Meta Ads e Google Ads para extrair dados brutos de campanhas, ad sets, orçamentos e métricas de performance.
*   **Módulo de Processamento de Dados (Data Processor):** Irá processar os dados brutos, calcular métricas de pacing (spend vs. orçamento diário/mensal), CPA, ROAS e outras métricas relevantes. Também normalizará os dados para um formato unificado.
*   **Módulo de Regras e Alertas (Alerts Engine):** Conterá a lógica para avaliar os dados processados contra regras pré-definidas (e.g., CPA acima do limite, orçamento diário não atingido, limite mensal próximo) e disparar alertas.
*   **Módulo de Notificação (Notification Handler):** Responsável por enviar os alertas gerados para os canais de comunicação configurados (e.g., e-mail, Slack, webhook).
*   **Módulo de Configuração (Configuration Manager):** Gerenciará as credenciais das APIs, limites de CPA/ROAS, orçamentos mensais e configurações de notificação. As credenciais serão armazenadas como variáveis de ambiente.

## 3. Fluxo de Dados

O fluxo de dados na solução seguirá os seguintes passos:

1.  **Agendamento:** Um agendador (e.g., cron job) iniciará o processo de coleta de dados em intervalos regulares.
2.  **Coleta:** O **Módulo de Coleta de Dados** fará requisições às APIs do Meta Ads e Google Ads, utilizando as credenciais fornecidas via **Módulo de Configuração**.
3.  **Armazenamento Temporário:** Os dados brutos coletados podem ser armazenados temporariamente em memória ou em um arquivo local para processamento.
4.  **Processamento:** O **Módulo de Processamento de Dados** consumirá os dados brutos, realizará os cálculos necessários e os transformará em um formato padronizado.
5.  **Avaliação de Regras:** O **Módulo de Regras e Alertas** receberá os dados processados e aplicará as regras de monitoramento.
6.  **Disparo de Alertas:** Se alguma regra for violada, o **Módulo de Regras e Alertas** gerará um alerta.
7.  **Notificação:** O **Módulo de Notificação** enviará o alerta para os canais configurados.

```mermaid
graph TD
    A[Agendador] --> B(Módulo de Coleta de Dados)
    B --> C{APIs Meta Ads & Google Ads}
    C --> D[Dados Brutos]
    D --> E(Módulo de Processamento de Dados)
    E --> F[Dados Processados]
    F --> G(Módulo de Regras e Alertas)
    G --> H{Regras de Alerta}
    H -- Alerta Disparado --> I(Módulo de Notificação)
    I --> J[Canais de Notificação]
    K[Módulo de Configuração] -- Credenciais & Configs --> B
    K -- Limites & Regras --> G
```

## 4. Tecnologias Propostas

*   **Linguagem de Programação:** Python (devido à sua vasta biblioteca para APIs e processamento de dados).
*   **SDKs/Bibliotecas:**
    *   `facebook-business` SDK para Meta Ads API.
    *   `google-ads` Python client library para Google Ads API.
*   **Gerenciamento de Variáveis de Ambiente:** `python-dotenv`.
*   **Agendamento:** `APScheduler` ou `cron` (para agendamento no sistema operacional).
*   **Notificação:** `requests` para webhooks, `smtplib` para e-mail, ou bibliotecas específicas para Slack/Teams.

## 5. Estrutura de Dados (Exemplo de Saída Processada)

Os dados processados para cada campanha/ad set podem ter a seguinte estrutura:

| Campo               | Tipo     | Descrição                                                                 |
| :------------------ | :------- | :------------------------------------------------------------------------ |
| `platform`          | String   | `meta` ou `google`                                                        |
| `account_id`        | String   | ID da conta de anúncios                                                   |
| `campaign_id`       | String   | ID da campanha                                                            |
| `campaign_name`     | String   | Nome da campanha                                                          |
| `date`              | Date     | Data da métrica                                                           |
| `daily_budget`      | Float    | Orçamento diário configurado                                              |
| `monthly_budget`    | Float    | Orçamento mensal (calculado ou configurado)                               |
| `spend_today`       | Float    | Gasto total no dia                                                        |
| `spend_month_to_date`| Float    | Gasto total no mês até a data atual                                       |
| `cpa`               | Float    | Custo por Aquisição                                                       |
| `roas`              | Float    | Retorno sobre o Gasto com Anúncios                                        |
| `target_cpa`        | Float    | CPA alvo (configurado)                                                    |
| `target_roas`       | Float    | ROAS alvo (configurado)                                                   |
| `pacing_status`     | String   | `on_track`, `under_pacing`, `over_pacing`                                 |
| `delivery_status`   | String   | `delivering`, `under_delivery` (para orçamento diário não entregue)       |
| `monthly_limit_status`| String   | `ok`, `approaching_limit`, `over_limit`                                   |

## 6. Gerenciamento de Credenciais

As credenciais das APIs (tokens de acesso, IDs de cliente, segredos de cliente) não serão armazenadas diretamente no código-fonte. Em vez disso, serão carregadas de variáveis de ambiente no momento da execução. Isso garante segurança e flexibilidade para diferentes ambientes (desenvolvimento, produção).

Um arquivo `.env` pode ser usado para definir essas variáveis localmente, e em ambientes de produção, as variáveis de ambiente do sistema serão utilizadas.

## 7. Próximos Passos

Com a arquitetura definida, os próximos passos incluem a implementação da integração com as APIs, o desenvolvimento da lógica de processamento e alertas, e a criação de testes e documentação.


## 8. Diagrama da Arquitetura

![Diagrama da Arquitetura](https://private-us-east-1.manuscdn.com/sessionFile/P11gLZjZBLScLW0JwPF7le/sandbox/2BmdpQr4Yq4STdHKa8o34a-images_1767834625567_na1fn_L2hvbWUvdWJ1bnR1L2FyY2hpdGVjdHVyZV9kaWFncmFt.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvUDExZ0xaalpCTFNjTFcwSndQRjdsZS9zYW5kYm94LzJCbWRwUXI0WXE0U1RkSEthOG8zNGEtaW1hZ2VzXzE3Njc4MzQ2MjU1NjdfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyRnlZMmhwZEdWamRIVnlaVjlrYVdGbmNtRnQucG5nIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk4NzYxNjAwfX19XX0_&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=Zrad3TkAG7Hha3kA2VO42detKT1iQ7VyVLmtjJDU1aIJkE5iizVNjOmznofjeIGk7vBjYvD~pDlkhPzpIF9pPXAV5js3IMNxmn3RDChgefCvhIYgQXtTs7fvLhz1jrNG~Vly~DHy1db4kX5WHMTFQgb-PbD6ace0GAhIZEmg4QaZKXUPqSfm6CcpaVVGxuUNmPAD3qv7WTRJAWXTcBYTMYliX5WArvnkMFaco0hoe8TeiaeRJVcGD1FkCmZptgon4laCy863MeeB2q-PhUEi~KM2DPNyUnLPqDm4XeqEjd04zk3hu5gDtq4ib-Xsf2d1BkHo55jZG3chHd~mt4g-Ug__)
