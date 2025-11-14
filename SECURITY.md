# Segurança para Produção - Simulador de Preços EUROCHEM

## ✅ Implementações de Segurança

### 1. **Validação de Entrada**
- ✅ Sanitização de parâmetros (máx 100 caracteres para material)
- ✅ Validação de tipos de dados (material = string, quantidade = float)
- ✅ Limites de range (quantidade: 0 < x ≤ 1.000.000)
- ✅ Rejeição de JSON inválido

### 2. **Segurança HTTP**
- ✅ Headers de segurança via Flask-Talisman:
  - `Strict-Transport-Security` (força HTTPS)
  - `Content-Security-Policy` (mitiga XSS)
  - `X-Frame-Options: DENY` (evita clickjacking)
  - `X-Content-Type-Options: nosniff`
  - `X-XSS-Protection`

### 3. **Sessions & Cookies**
- ✅ Cookies com flag `Secure` (apenas HTTPS)
- ✅ Flag `HttpOnly` (inacessível via JavaScript)
- ✅ `SameSite=Lax` (proteção contra CSRF)
- ✅ Timeout de sessão: 1 hora

### 4. **Rate Limiting**
- ✅ `/materiais`: 100 requisições/hora
- ✅ `/calcular`: 200 requisições/hora
- ✅ Global: 50 requisições/hora (padrão)

### 5. **CORS**
- ✅ Restringido a origens específicas (variável `ALLOWED_ORIGINS`)
- ✅ Apenas rotas `/api/*` expostas

### 6. **Logging & Monitoramento**
- ✅ Logs rotacionados (máx 10MB por arquivo, 10 backups)
- ✅ Registro de todos os erros com stack trace
- ✅ Arquivo de log: `logs/app.log`

### 7. **Cache**
- ✅ Dados em memória com expiração (1 hora)
- ✅ Reduz carga do disco e ataques de força bruta
- ✅ Atualização automática após expiração

### 8. **Tratamento de Erros**
- ✅ Mensagens de erro genéricas ao cliente
- ✅ Logs detalhados apenas no servidor
- ✅ Handlers customizados para 404 e 500

---

## 🚀 Configuração para Produção

### Instalação de dependências
```bash
pip install -r requirements.txt
```

### Gerar SECRET_KEY
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Criar arquivo `.env`
```bash
cp .env.example .env
# Editar .env com valores reais
```

### Iniciar com Gunicorn (recomendado)
```bash
# Single worker (teste)
gunicorn -w 1 -b 0.0.0.0:5000 app_production:app

# Multiple workers (produção - ajustar conforme CPU cores)
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app_production:app

# Com systemd socket
gunicorn -w 4 --bind unix:/run/eurochem.sock app_production:app
```

### Proxy Reverso (Nginx)
```nginx
server {
    listen 443 ssl http2;
    server_name seu-dominio.com;
    
    ssl_certificate /etc/ssl/certs/seu-cert.pem;
    ssl_certificate_key /etc/ssl/private/sua-key.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Arquivo de Configuração Systemd (Ubuntu/CentOS)
```ini
# /etc/systemd/system/eurochem.service
[Unit]
Description=EUROCHEM Simulador de Preços
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/eurochem
Environment="PATH=/var/www/eurochem/venv/bin"
EnvironmentFile=/var/www/eurochem/.env
ExecStart=/var/www/eurochem/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 app_production:app
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 🔒 Checklist de Segurança Antes de Publicar

- [ ] SECRET_KEY configurado em `.env` (não em código)
- [ ] ALLOWED_ORIGINS definidos corretamente
- [ ] HTTPS/SSL certificado válido
- [ ] Proxy reverso (Nginx/Apache) configurado
- [ ] debug=False em produção
- [ ] Gunicorn/WSGI em uso (não Flask dev server)
- [ ] Arquivo de dados fora da web root
- [ ] Permissões de arquivo: 600 para `.env`, 755 para diretórios
- [ ] Logs rotacionados e monitorados
- [ ] Rate limiting testado
- [ ] Firewall configurado (bloquear IPs suspeitos)
- [ ] Backup automático dos dados
- [ ] Teste de carga realizado

---

## 🚨 O QUE NÃO FAZER EM PRODUÇÃO

❌ **NÃO use `app.run(debug=True)`**
❌ **NÃO deixe SECRET_KEY no código-fonte**
❌ **NÃO exponha variáveis de ambiente em logs**
❌ **NÃO execute sem proxy reverso**
❌ **NÃO confie em CORS sozinho para segurança**
❌ **NÃO ignore avisos de SSL/TLS**

---

## 📋 Referências

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security](https://flask.palletsprojects.com/en/2.3.x/security/)
- [Gunicorn Docs](https://docs.gunicorn.org/)
- [CWE/SANS Top 25](https://cwe.mitre.org/top25/)
