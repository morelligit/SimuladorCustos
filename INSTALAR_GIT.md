# ⚠️ ERRO: Git não está instalado

## Solução Rápida - 2 OPÇÕES

### ✅ OPÇÃO 1: Download Manual (Recomendado)

1. **Abra o navegador** e acesse:
   ```
   https://git-scm.com/download/win
   ```

2. **Clique no botão verde** "Click here to download" ou "Download for Windows"

3. **Execute o arquivo** `.exe` que foi baixado (vai aparecer na pasta Downloads)

4. **Siga os passos da instalação:**
   - Clique "Next" várias vezes
   - Quando pedir "Use Git from PowerShell", deixe marcado
   - Clique "Install"
   - Clique "Finish"

5. **Feche e abra novamente o PowerShell**

6. **Teste se funcionou:**
   ```powershell
   git --version
   ```
   Deve aparecer algo como: `git version 2.42.0.windows.2`

---

### ✅ OPÇÃO 2: Usar Script (Automático)

Na pasta do projeto, você encontrará um arquivo chamado `instalar_git.bat`

1. **Clique com botão direito** em `instalar_git.bat`
2. **Selecione "Executar como administrador"**
3. **Deixe a instalação terminar** (vai aparecer uma janela preta)
4. **Feche o PowerShell e abra novamente**

---

## 🔧 APÓS INSTALAR GIT

Execute estes comandos NO PowerShell:

```powershell
# Configure seu nome
git config --global user.name "Bruno Morelli"

# Configure seu email
git config --global user.email "seu-email@gmail.com"

# Agora entre na pasta do projeto
cd "C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\Python\SimuladorCustos"

# E execute os comandos Git
git init
git add .
git commit -m "Projeto SimuladorCustos"
```

---

## ❓ QUAL A DIFERENÇA?

**Sem Git:** Você não consegue usar GitHub/Render  
**Com Git:** Você consegue enviar código para GitHub e publicar online

Git é como um "gerenciador de versões" - mantém histórico de todas as mudanças do seu código.

---

## 💡 PRÓXIMO PASSO

Depois de instalar Git, volte aqui e execute os comandos do arquivo `PUBLICAR_PASSO_A_PASSO.md`

