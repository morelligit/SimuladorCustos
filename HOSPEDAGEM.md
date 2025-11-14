# Guia de Hospedagem Gratuita - Simulador de Custos EUROCHEM

## ⭐ MELHORES OPÇÕES GRATUITAS

### 1. **Render** (RECOMENDADO - Muito fácil)
- ✅ Grátis por 750h/mês (suficiente para rodarem 24/7)
- ✅ Deploy automático do GitHub
- ✅ SSL/HTTPS grátis
- ✅ Banco de dados PostgreSQL grátis
- ⏱️ Pode desativar após 15 min de inatividade (plano free)

**Como fazer:**
1. Crie conta em https://render.com
2. Conecte seu repositório GitHub
3. Clique "New+" → "Web Service"
4. Escolha Python
5. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn -w 4 -b 0.0.0.0:$PORT app_production:app`
6. Deploy automático!

---

### 2. **Heroku** (Mudou modelo, mas ainda tem free tier limitado)
- ⚠️ Removeu free dynos em 2022, mas ainda oferece $5/mês crédito
- ✅ Muito fácil de usar
- ✅ Git push = deploy automático

---

### 3. **Railway.app** (Novo e excelente)
- ✅ Grátis $5/mês (suficiente para app leve)
- ✅ Deploy fácil do GitHub
- ✅ SSL/HTTPS incluído

**Como fazer:**
1. Acesse https://railway.app
2. "New Project" → "Deploy from GitHub"
3. Autorize e escolha seu repositório
4. Configurar `Procfile` com:
   ```
   web: gunicorn -w 4 -b 0.0.0.0:$PORT app_production:app
   ```

---

### 4. **Replit** (Ideal para teste rápido)
- ✅ Grátis
- ✅ Hospedagem 24/7 com plano pago ($7/mês)
- ✅ Interface visual, sem terminal
- ⚠️ Pode ser lento

---

### 5. **PythonAnywhere** (Especializado em Python)
- ✅ Grátis com limitações
- ✅ Interface web amigável
- ⏱️ App dorme após 3 meses de inatividade (free)

---

## 📋 PASSO A PASSO - USANDO RENDER (Recomendado)

### PASSO 1: Preparar seu repositório GitHub

```powershell
# 1. Instale Git se não tiver
# 2. Na pasta do projeto, execute:
cd 'C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\Python\SimuladorCustos'

# Inicialize Git
git init
git add .
git commit -m "Projeto SimuladorCustos pronto para deploy"

# Conecte ao repositório remoto no GitHub
git remote add origin https://github.com/SEU_USUARIO/SimuladorCustos.git
git branch -M main
git push -u origin main
```

### PASSO 2: Criar arquivos necessários para deploy

#### Arquivo: `Procfile`
```
web: gunicorn -w 4 -b 0.0.0.0:$PORT app_production:app
```

#### Arquivo: `.env.production`
```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=seu-chave-super-secreta-aqui
ALLOWED_ORIGINS=seu-dominio.onrender.com,localhost:5000
DATA_FILE=data/MB52.txt
```

#### Arquivo: `runtime.txt` (especifica versão Python)
```
python-3.11.0
```

### PASSO 3: Deploy no Render

1. Acesse https://render.com
2. Faça login com GitHub
3. Clique **"New +" → "Web Service"**
4. Selecione seu repositório `SimuladorCustos`
5. Configure:
   - **Name:** `simulador-custos` (sem espaços)
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn -w 4 -b 0.0.0.0:$PORT app_production:app`
   - **Plan:** Free
6. Clique **"Create Web Service"**
7. Aguarde 2-3 minutos
8. Seu site estará em: `https://simulador-custos.onrender.com`

### PASSO 4: Configurar variáveis de ambiente no Render

1. No painel do Render, vá em **"Environment"**
2. Adicione:
   - `SECRET_KEY`: `python -c "import secrets; print(secrets.token_hex(32))"`
   - `FLASK_ENV`: `production`
   - `FLASK_DEBUG`: `False`
   - `ALLOWED_ORIGINS`: `simulador-custos.onrender.com`

---

## 🔄 COMPARTILHAMENTO COM EQUIPE

### Opção 1: GitHub (Recomendado)
```bash
# Crie repositório privado no GitHub
# Compartilhe com a equipe via Settings → Collaborators
# Sua URL: https://github.com/SEU_USUARIO/SimuladorCustos
```

### Opção 2: Link Direto
- Após deploy: **https://simulador-custos.onrender.com**
- Compartilhe este link com qualquer pessoa
- Funciona em qualquer navegador

### Opção 3: Arquivo ZIP
```powershell
# Comprimir projeto
Compress-Archive -Path SimuladorCustos -DestinationPath SimuladorCustos.zip
```

---

## 💰 COMPARAÇÃO DE CUSTOS

| Plataforma | Preço | Ideal Para |
|-----------|-------|-----------|
| **Render** | Grátis (750h/mês) | ⭐ Projetos pequenos/médios |
| **Railway** | $5/mês | Apps de baixo uso |
| **Heroku** | ~$7/mês (dyno) | Já estabelecido |
| **PythonAnywhere** | Grátis (limitado) | Prototipagem rápida |
| **AWS** | $1-5/mês | Produção escalável |
| **Google Cloud** | $0 (free tier) | Produção robusta |
| **Azure** | $0-15/mês | Corporativo |

---

## 🚀 OPÇÃO ULTRA-RÁPIDA: Usar app.py em vez de app_production.py

Se der problema com `app_production.py`, use o `app.py` original:

**Procfile alternativo:**
```
web: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
```

---

## ⚠️ CHECKLIST ANTES DE FAZER DEPLOY

- [ ] `requirements.txt` atualizado com todas as dependências
- [ ] `.env.production` com variáveis seguras
- [ ] `Procfile` criado na raiz do projeto
- [ ] `runtime.txt` especificando Python 3.11
- [ ] GitHub repositório criado e atualizado
- [ ] Dados (`data/MB52.txt`) inclusos no repositório
- [ ] `templates/` e `static/` na pasta raiz

---

## 🔗 LINKS ÚTEIS

- Render: https://render.com
- Railway: https://railway.app
- Heroku: https://heroku.com
- PythonAnywhere: https://pythonanywhere.com
- Gunicorn Docs: https://gunicorn.org/
- GitHub: https://github.com

---

## ❓ DÚVIDAS COMUNS

**P: Pode derrubar meu app?**  
R: Render pode desativar apps inativos após 15 min, mas retoma automaticamente.

**P: Meus dados são seguros?**  
R: Sim, configure `.env` com dados sensíveis. Nunca commit `.env` no GitHub.

**P: Quantas pessoas podem acessar?**  
R: Ilimitado no plano free, com limitação de CPU/memória.

**P: Como atualizar o código?**  
R: `git push` no GitHub → Render redeploy automático

---

## 🎯 PRÓXIMOS PASSOS RECOMENDADOS

1. **Criar repositório GitHub** (5 min)
2. **Fazer deploy no Render** (15 min)
3. **Compartilhar URL com equipe** (2 min)
4. **Testar em produção** (10 min)
5. **Configurar domínio customizado** (opcional - pago)

