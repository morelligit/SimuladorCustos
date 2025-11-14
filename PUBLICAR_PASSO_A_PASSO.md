# 🚀 Como Publicar seu Projeto - PASSO A PASSO SIMPLES

## O QUE VOCÊ TEM AGORA?
Seu projeto está rodando no seu computador em: **http://127.0.0.1:5000**

## O QUE VOCÊ QUER?
Colocar o projeto online para que outras pessoas acessem de qualquer lugar, sem precisar usar seu computador.

---

## 🎯 SOLUÇÃO SIMPLES EM 3 PASSOS

### **PASSO 1: Criar uma conta no GitHub** (Site para guardar código)
GitHub é um "Google Drive" para código. É gratuito.

**Como fazer:**
1. Abra: https://github.com
2. Clique em **"Sign up"** (Cadastrar)
3. Preencha:
   - Email
   - Senha
   - Nome de usuário (ex: "bruno-morelli")
4. Confirme o email
5. **Pronto! Sua conta GitHub está criada** ✅

---

### **PASSO 2: Enviar seu código para o GitHub**
Você vai copiar todos os seus arquivos (Python, HTML, CSS, dados) para o GitHub.

**Como fazer (no terminal PowerShell):**

```powershell
# 1. Entre na pasta do seu projeto
cd "C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\Python\SimuladorCustos"

# 2. Prepare o Git
git init
git add .
git commit -m "Projeto SimuladorCustos pronto"

# 3. Vá no GitHub e crie um novo repositório:
#    - Site: https://github.com/new
#    - Nome: SimuladorCustos
#    - Descrição: Simulador de Preços EUROCHEM
#    - Deixe público
#    - NÃO marque "Add README"
#    - Clique "Create repository"

# 4. Agora copie e execute este comando (mude SEU_USUARIO para seu login do GitHub):
git remote add origin https://github.com/SEU_USUARIO/SimuladorCustos.git
git branch -M main
git push -u origin main

# 5. Se pedir usuário/senha, use:
#    - Usuário: seu email do GitHub
#    - Senha: seu token (gere em: https://github.com/settings/tokens)
```

**Resultado:** Seu código agora está no GitHub! ✅

---

### **PASSO 3: Publicar no Render (hospedagem gratuita)**
Render é um serviço que roda seu app 24/7 na internet. Gratuito!

**Como fazer:**

1. **Acesse:** https://render.com
2. **Clique em "Sign up"** (cadastre com sua conta GitHub)
3. **Autorize o Render** a acessar seu GitHub
4. **Clique em "New +"** e selecione **"Web Service"**
5. **Escolha seu repositório:** "SimuladorCustos"
6. **Configure:**
   - **Name:** `simulador-custos` (sem espaços)
   - **Region:** Escolha a mais próxima do Brasil (São Paulo ou N. Virginia)
   - **Branch:** `main`
   - **Build Command:** deixe em branco (Render detecta automaticamente)
   - **Start Command:** deixe em branco
7. **Scroll down e configure:**
   - **Environment:** Python 3
8. **Clique em "Create Web Service"**
9. **Aguarde 3-5 minutos** enquanto o Render faz deploy

**Resultado:** Seu site estará disponível em uma URL como:
```
https://simulador-custos.onrender.com
```

**Compartilhe este link com sua equipe!** ✅

---

## 📋 RESUMO VISUAL

```
SEU COMPUTADOR (local)
     ↓
  GitHub (armazena código)
     ↓
  Render (publica online)
     ↓
QUALQUER PESSOA ACESSA: https://simulador-custos.onrender.com
```

---

## 🔄 DEPOIS: Como Atualizar o Código

Toda vez que fizer mudanças no código:

```powershell
# 1. Entre na pasta
cd "C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\Python\SimuladorCustos"

# 2. Envie as mudanças
git add .
git commit -m "Descrição da mudança"
git push

# 3. Render detecta automaticamente e redeploy!
# Seu site atualiza em 2-3 minutos
```

---

## ❓ DÚVIDAS COMUNS

**P: Preciso manter meu computador ligado?**  
R: NÃO! Render roda na nuvem 24/7.

**P: Custa dinheiro?**  
R: NÃO! Render é grátis. Pode usar 750 horas/mês (o mês tem ~730 horas).

**P: Quantas pessoas podem acessar?**  
R: ILIMITADAS! Todos podem acessar a mesma URL.

**P: Minha senha fica segura?**  
R: SIM! Nunca commit `.env` no GitHub. Coloque variáveis sensíveis no Render.

**P: E se der erro no Render?**  
R: Render mostra logs. Você pode fazer debug facilmente.

---

## 🎁 BÔNUS: Usar domínio próprio (opcional)

Se quiser um domínio mais profissional como `simulador.eurochem.com.br`:

1. Compre domínio em: https://registro.br (Brasileiro) ou https://namecheap.com
2. No Render, vá em **Settings → Custom Domain**
3. Configure os DNS do seu domínio

Mas para começar, a URL do Render é suficiente!

---

## ✅ CHECKLIST FINAL

- [ ] Tenho conta no GitHub
- [ ] Meu código está no GitHub
- [ ] Tenho conta no Render
- [ ] Cliquei em "Create Web Service"
- [ ] Aguardei 5 minutos o deploy
- [ ] Meu site está online em: `https://simulador-custos.onrender.com`
- [ ] Compartilhei o link com minha equipe

---

## 📞 PRECISA DE AJUDA?

Se você confirmar os passos abaixo, eu posso ajudar diretamente:

1. Seu login do GitHub (username)
2. Se conseguiu fazer o login no GitHub
3. Onde ficou preso no processo

