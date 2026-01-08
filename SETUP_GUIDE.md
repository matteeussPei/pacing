# Guia de Configuração - Passo a Passo

Este guia explica como obter cada credencial e configuração necessária para o projeto funcionar.

---

## 1. Credenciais Meta Ads (Facebook/Instagram)

### 1.1 Criar um App no Facebook Developers

1. Acesse [developers.facebook.com](https://developers.facebook.com/)
2. Clique em **Meus Apps** → **Criar App**
3. Escolha **Negócios** como tipo de app
4. Preencha o nome do app e e-mail de contato
5. Após criar, vá em **Configurações** → **Básico**
   - Copie o **ID do App** → `META_APP_ID`
   - Copie a **Chave Secreta do App** → `META_APP_SECRET`

### 1.2 Obter Access Token

1. No painel do app, vá em **Ferramentas** → **Graph API Explorer**
2. Selecione seu app no dropdown
3. Clique em **Gerar Token de Acesso**
4. Adicione as permissões necessárias:
   - `ads_read`
   - `ads_management`
   - `business_management`
5. Copie o token gerado → `META_ACCESS_TOKEN`

> ⚠️ **Importante**: O token gerado expira. Para produção, gere um **token de longa duração** ou use um **System User Token**:
> - Vá em **Business Manager** → **Configurações de Negócio** → **Usuários do Sistema**
> - Crie um usuário do sistema e gere um token permanente

### 1.3 Obter ID da Conta de Anúncios

1. Acesse [business.facebook.com](https://business.facebook.com/)
2. Vá em **Configurações de Negócio** → **Contas** → **Contas de Anúncios**
3. Selecione sua conta de anúncios
4. O ID aparece na URL ou nos detalhes (formato: `act_XXXXXXXXX`)
5. Copie o ID completo → `META_AD_ACCOUNT_ID`

---

## 2. Credenciais Google Ads

### 2.1 Obter Developer Token

1. Acesse [ads.google.com](https://ads.google.com/) e faça login
2. Clique no ícone **Ferramentas e Configurações** (chave inglesa)
3. Em **Configuração**, clique em **Centro de API**
4. Se ainda não tiver, solicite acesso à API
5. Após aprovação, copie o **Developer Token** → `GOOGLE_ADS_DEVELOPER_TOKEN`

> 💡 **Nota**: Para teste, você pode usar o token em modo de teste (Test Account). Para produção, precisa de aprovação.

### 2.2 Configurar OAuth 2.0 (Client ID e Secret)

1. Acesse [console.cloud.google.com](https://console.cloud.google.com/)
2. Crie um novo projeto ou selecione um existente
3. Vá em **APIs e Serviços** → **Biblioteca**
4. Pesquise e ative a **Google Ads API**
5. Vá em **APIs e Serviços** → **Credenciais**
6. Clique em **Criar Credenciais** → **ID do cliente OAuth**
7. Configure a tela de consentimento OAuth (se solicitado)
8. Escolha **Aplicativo para computador** como tipo
9. Copie:
   - **ID do cliente** → `GOOGLE_ADS_CLIENT_ID`
   - **Chave secreta do cliente** → `GOOGLE_ADS_CLIENT_SECRET`

### 2.3 Obter Refresh Token

1. Use o script de autenticação do Google:

```python
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/adwords']

flow = InstalledAppFlow.from_client_config(
    {
        "installed": {
            "client_id": "SEU_CLIENT_ID",
            "client_secret": "SEU_CLIENT_SECRET",
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token"
        }
    },
    scopes=SCOPES
)

credentials = flow.run_local_server(port=0)
print(f"Refresh Token: {credentials.refresh_token}")
```

2. Execute o script e autorize no navegador
3. Copie o Refresh Token exibido → `GOOGLE_ADS_REFRESH_TOKEN`

### 2.4 Obter Customer ID

1. Acesse [ads.google.com](https://ads.google.com/)
2. O Customer ID aparece no canto superior direito (formato: `XXX-XXX-XXXX`)
3. Copie sem os hífens (apenas números) → `GOOGLE_ADS_CUSTOMER_ID`

---

## 3. Microsoft Teams - Incoming Webhook

### 3.1 Criar o Webhook

1. Abra o **Microsoft Teams**
2. Vá até o canal onde deseja receber os alertas
3. Clique nos **três pontos** (⋯) ao lado do nome do canal
4. Selecione **Conectores** (ou **Gerenciar canal** → **Conectores**)
5. Procure por **Incoming Webhook** e clique em **Configurar**
6. Dê um nome (ex.: "Alertas de Pacing") e opcionalmente um ícone
7. Clique em **Criar**
8. Copie a URL gerada → `TEAMS_WEBHOOK_URL`

> 💡 A URL tem o formato: `https://outlook.office.com/webhook/...`

### 3.2 Configurações Opcionais

No `.env`, você pode personalizar:

```env
TEAMS_USE_CARD=true          # Usar card rico em vez de texto simples
TEAMS_CARD_TITLE=Alertas     # Título do card
TEAMS_DASHBOARD_URL=https://... # Link para botão "Abrir Dashboard"
```

---

## 4. E-mail (SMTP)

### 4.1 Usando Office 365 / Outlook

```env
EMAIL_SMTP_HOST=smtp.office365.com
EMAIL_SMTP_PORT=587
EMAIL_SMTP_USER=seu-email@empresa.com
EMAIL_SMTP_PASSWORD=sua-senha
EMAIL_USE_TLS=true
EMAIL_FROM=seu-email@empresa.com
EMAIL_TO=destino1@email.com,destino2@email.com
```

> ⚠️ Se usar autenticação moderna (MFA), crie uma **Senha de App** nas configurações de segurança da conta.

### 4.2 Usando Gmail

```env
EMAIL_SMTP_HOST=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_SMTP_USER=seu-email@gmail.com
EMAIL_SMTP_PASSWORD=sua-senha-de-app
EMAIL_USE_TLS=true
EMAIL_FROM=seu-email@gmail.com
EMAIL_TO=destino@email.com
```

**Para Gmail, crie uma Senha de App:**
1. Acesse [myaccount.google.com/security](https://myaccount.google.com/security)
2. Ative a **Verificação em duas etapas** (se ainda não estiver)
3. Vá em **Senhas de app**
4. Crie uma senha para "E-mail" em "Windows"
5. Use essa senha de 16 caracteres → `EMAIL_SMTP_PASSWORD`

### 4.3 Usando Amazon SES

```env
EMAIL_SMTP_HOST=email-smtp.us-east-1.amazonaws.com
EMAIL_SMTP_PORT=587
EMAIL_SMTP_USER=AKIAXXXXXXXXXXXXXXXX
EMAIL_SMTP_PASSWORD=sua-secret-key
EMAIL_USE_TLS=true
EMAIL_FROM=verificado@seudominio.com
EMAIL_TO=destino@email.com
```

---

## 5. Agendamento (Execução Automática)

### 5.1 Windows Task Scheduler

1. Abra o **Agendador de Tarefas** (Task Scheduler)
2. Clique em **Criar Tarefa Básica**
3. Configure:
   - Nome: "Pacing Monitor"
   - Gatilho: Diariamente (ou a cada X horas)
   - Ação: **Iniciar um programa**
   - Programa: `C:\Users\Naçao digital\Desktop\Pacing\.venv\Scripts\python.exe`
   - Argumentos: `C:\Users\Naçao digital\Desktop\Pacing\main.py`
   - Iniciar em: `C:\Users\Naçao digital\Desktop\Pacing`

### 5.2 Linux/Mac (cron)

Edite o crontab:

```bash
crontab -e
```

Adicione (exemplo: a cada 2 horas):

```cron
0 */2 * * * cd /caminho/para/Pacing && .venv/bin/python main.py >> /var/log/pacing.log 2>&1
```

---

## 6. Validação Final

Após configurar o `.env`, teste:

```powershell
# Teste de alertas (dados estáticos)
& "C:/Users/Naçao digital/Desktop/Pacing/.venv/Scripts/python.exe" "C:/Users/Naçao digital/Desktop/Pacing/scripts/try_alerts.py"

# Execução completa (requer credenciais válidas)
& "C:/Users/Naçao digital/Desktop/Pacing/.venv/Scripts/python.exe" "C:/Users/Naçao digital/Desktop/Pacing/main.py"
```

Se tudo estiver correto, você verá os alertas no console, no Teams e/ou por e-mail.

---

## Dúvidas Frequentes

**Q: O token do Meta expirou, o que fazer?**  
R: Gere um novo token ou use um System User Token (não expira).

**Q: Google Ads retorna erro de permissão?**  
R: Verifique se o Customer ID está correto e se o Developer Token tem acesso à conta.

**Q: Teams não recebe mensagens?**  
R: Confirme que a URL do webhook está correta e que o canal permite conectores externos.

**Q: E-mail não envia?**  
R: Verifique se TLS está habilitado e se a senha/senha de app está correta. Alguns provedores bloqueiam "apps menos seguros".
