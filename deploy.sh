#!/bin/bash
# Script de deployment para produção - EUROCHEM Simulador de Preços

set -e

echo "=== EUROCHEM - Deployment em Produção ==="

# Verificar se está em produção
if [ "$1" != "prod" ]; then
    echo "Uso: ./deploy.sh prod"
    exit 1
fi

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}[1/7] Verificando dependências...${NC}"
python3 --version
pip --version

echo -e "${YELLOW}[2/7] Criando ambiente virtual...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate

echo -e "${YELLOW}[3/7] Instalando/atualizando pacotes...${NC}"
pip install --upgrade pip
pip install -r requirements.txt

echo -e "${YELLOW}[4/7] Verificando configuração de ambiente...${NC}"
if [ ! -f ".env" ]; then
    echo -e "${RED}ERRO: Arquivo .env não encontrado!${NC}"
    echo "Copie .env.example para .env e configure os valores"
    exit 1
fi

# Validar .env
if ! grep -q "SECRET_KEY" .env; then
    echo -e "${RED}ERRO: SECRET_KEY não configurado em .env${NC}"
    exit 1
fi

echo -e "${YELLOW}[5/7] Criando diretório de logs...${NC}"
mkdir -p logs
chmod 755 logs

echo -e "${YELLOW}[6/7] Verificando arquivo de dados...${NC}"
if [ ! -f "$(grep DATA_FILE .env | cut -d '=' -f 2)" ]; then
    echo -e "${RED}AVISO: Arquivo de dados não encontrado. Configure DATA_FILE em .env${NC}"
fi

echo -e "${YELLOW}[7/7] Testando aplicação...${NC}"
python3 -c "from app_production import app; print('✓ App importado com sucesso')"

echo -e "${GREEN}✓ Deployment preparado com sucesso!${NC}"
echo ""
echo "Próximos passos:"
echo "1. Executar com Gunicorn:"
echo "   gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app_production:app"
echo ""
echo "2. Ou usar systemd (recomendado):"
echo "   sudo systemctl start eurochem"
echo "   sudo systemctl status eurochem"
echo ""
echo "3. Configurar Nginx como proxy reverso (ver SECURITY.md)"
echo ""
