from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from flask_talisman import Talisman
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import pandas as pd
import os
import logging
from logging.handlers import RotatingFileHandler
import json

# Configuração de logging
if not os.path.exists('logs'):
    os.mkdir('logs')

file_handler = RotatingFileHandler('logs/app.log', maxBytes=10240000, backupCount=10)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
))
file_handler.setLevel(logging.INFO)

app = Flask(__name__)

# Configurações de segurança
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = 3600  # 1 hora

# Segurança - Headers HTTP
Talisman(app, 
    force_https=False,
    strict_transport_security=False,
    content_security_policy={
        'default-src': "'self'",
        'script-src': "'self' 'unsafe-inline'",
        'style-src': "'self' 'unsafe-inline'",
        'img-src': "'self' data:",
    }
)

# CORS - Restringir origens
CORS(app, resources={r"/api/*": {"origins": os.environ.get('ALLOWED_ORIGINS', 'localhost:5000')}})

# Rate limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Logging
app.logger.addHandler(file_handler)
app.logger.setLevel(logging.INFO)
app.logger.info('Aplicação iniciada em modo de produção')

# Configurações
DATA_FILE = os.environ.get('DATA_FILE', 
    r"C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\COI - Dados - Documentos\1 - Extração SAP Hana\MB52\MB52.txt")

# Cache de dados para evitar leituras repetidas
_data_cache = None
_cache_timestamp = None
CACHE_EXPIRY = 3600  # 1 hora

def get_cached_data():
    """Retorna dados em cache ou recarrega se expirado"""
    global _data_cache, _cache_timestamp
    import time
    
    now = time.time()
    if _data_cache is not None and _cache_timestamp is not None:
        if (now - _cache_timestamp) < CACHE_EXPIRY:
            return _data_cache
    
    _data_cache = carregar_dados()
    _cache_timestamp = now
    return _data_cache

def carregar_dados():
    """Carrega dados do arquivo MB52 com tratamento de erros robusto"""
    try:
        if not os.path.exists(DATA_FILE):
            app.logger.error(f"Arquivo não encontrado: {DATA_FILE}")
            return pd.DataFrame()
        
        encodings = ['utf-16-le', 'utf-8', 'latin-1', 'cp1252']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(DATA_FILE, delimiter='\t', encoding=encoding, skiprows=2)
                app.logger.info(f"Dados carregados com sucesso - encoding: {encoding}")
                break
            except Exception as e:
                app.logger.debug(f"Falha com encoding {encoding}: {str(e)}")
                continue
        
        if df is None or df.empty:
            app.logger.warning("Nenhum dados carregado")
            return pd.DataFrame()
        
        # Limpeza de colunas
        df.columns = [col.strip() for col in df.columns]
        
        # Validação de colunas necessárias
        required_cols = ['Util.livre', 'Val.utiliz.livre', 'Material', 'Texto breve material']
        if not all(col in df.columns for col in required_cols):
            app.logger.error(f"Colunas obrigatórias faltando. Disponíveis: {df.columns.tolist()}")
            return pd.DataFrame()
        
        # Conversão de valores numéricos
        def converter_valor_brasileiro(valor):
            if pd.isna(valor) or valor == '' or valor is None:
                return 0.0
            try:
                if isinstance(valor, str):
                    valor = valor.strip().replace('.', '').replace(',', '.')
                return float(valor)
            except (ValueError, TypeError):
                return 0.0
        
        df['Util.livre_convert'] = df['Util.livre'].apply(converter_valor_brasileiro)
        df['Val.utiliz.livre_convert'] = df['Val.utiliz.livre'].apply(converter_valor_brasileiro)
        
        # Filtro de registros válidos
        df = df[(df['Util.livre_convert'] > 0) & (df['Val.utiliz.livre_convert'] > 0)]
        
        if df.empty:
            app.logger.warning("Nenhum registro válido após filtragem")
            return pd.DataFrame()
        
        # Cálculo de preço unitário
        df['Preço Unitário'] = df['Val.utiliz.livre_convert'] / df['Util.livre_convert']
        
        app.logger.info(f"Dados processados: {len(df)} registros válidos")
        return df
        
    except Exception as e:
        app.logger.error(f"Erro crítico ao carregar dados: {str(e)}", exc_info=True)
        return pd.DataFrame()

@app.route('/')
def index():
    """Página principal"""
    try:
        return render_template('index.html')
    except Exception as e:
        app.logger.error(f"Erro ao renderizar index.html: {str(e)}")
        return jsonify({'error': 'Erro ao carregar página'}), 500

@app.route('/materiais', methods=['GET'])
@limiter.limit("100 per hour")
def listar_materiais():
    """Retorna lista de materiais disponíveis com cache"""
    try:
        df = get_cached_data()
        if df.empty:
            return jsonify([])
        
        materiais = df[['Material', 'Texto breve material']].drop_duplicates().to_dict('records')
        app.logger.info(f"Materiais retornados: {len(materiais)}")
        return jsonify(materiais)
    except Exception as e:
        app.logger.error(f"Erro ao listar materiais: {str(e)}")
        return jsonify({'error': 'Erro interno do servidor'}), 500

@app.route('/calcular', methods=['POST'])
@limiter.limit("200 per hour")
def calcular():
    """Calcula preço baseado em material e quantidade com validação"""
    try:
        # Validação de entrada
        if not request.is_json:
            return jsonify({'error': 'Requisição inválida'}), 400
        
        data = request.get_json(silent=True)
        if not data:
            return jsonify({'error': 'Dados inválidos'}), 400
        
        # Sanitização e validação de parâmetros
        material = str(data.get('material', '')).strip()[:100]  # Limite de 100 chars
        
        try:
            quantidade = float(data.get('quantidade', 0))
            if quantidade <= 0 or quantidade > 1000000:  # Limite razoável
                return jsonify({'error': 'Quantidade inválida'}), 400
        except (ValueError, TypeError):
            return jsonify({'error': 'Quantidade deve ser um número'}), 400
        
        if not material:
            return jsonify({'error': 'Material é obrigatório'}), 400
        
        df = get_cached_data()
        if df.empty:
            return jsonify({'error': 'Dados não disponíveis'}), 500
        
        # Busca segura
        material_data = df[df['Material'] == material]
        if material_data.empty:
            app.logger.warning(f"Material não encontrado: {material}")
            return jsonify({'error': 'Material não encontrado'}), 404
        
        material_data = material_data.iloc[0]
        
        # Cálculo
        try:
            if 'Preço Unitário' in material_data:
                preco_unitario = float(material_data['Preço Unitário'])
            else:
                util = float(material_data['Util.livre_convert'])
                val = float(material_data['Val.utiliz.livre_convert'])
                preco_unitario = val / util if util > 0 else 0
            
            valor_total = preco_unitario * quantidade
            
            return jsonify({
                'preco_unitario': round(preco_unitario, 2),
                'valor_total': round(valor_total, 2)
            })
        except (ValueError, ZeroDivisionError) as e:
            app.logger.error(f"Erro ao calcular preço: {str(e)}")
            return jsonify({'error': 'Erro no cálculo'}), 500
            
    except Exception as e:
        app.logger.error(f"Erro em /calcular: {str(e)}", exc_info=True)
        return jsonify({'error': 'Erro interno do servidor'}), 500

@app.errorhandler(404)
def not_found(error):
    """Tratamento de página não encontrada"""
    app.logger.warning(f"404 - Página não encontrada: {request.path}")
    return jsonify({'error': 'Não encontrado'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Tratamento de erro interno"""
    app.logger.error(f"500 - Erro interno: {str(error)}", exc_info=True)
    return jsonify({'error': 'Erro interno do servidor'}), 500

if __name__ == '__main__':
    # NÃO USE debug=True EM PRODUÇÃO
    # Use um servidor WSGI como Gunicorn: gunicorn -w 4 -b 0.0.0.0:5000 app_production:app
    app.run(
        host='127.0.0.1',  # Alterar para 0.0.0.0 se atrás de proxy reverso
        port=5000,
        debug=False,
        use_reloader=False
    )
