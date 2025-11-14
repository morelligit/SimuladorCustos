from flask import Flask, render_template, request, jsonify
import pandas as pd
import os
import re

app = Flask(__name__)

# Configurações
DATA_FILE = r"C:\Users\bruno.morelli\OneDrive - EUROCHEM FERTILIZANTES TOCANTINS\COI - Dados - Documentos\1 - Extração SAP Hana\MB52\MB52.txt"

def carregar_dados():
    try:
        print(f"Tentando ler arquivo: {DATA_FILE}")
        print(f"Arquivo existe: {os.path.exists(DATA_FILE)}")
        
        # Tenta diferentes encodings
        encodings = ['utf-16-le', 'utf-8', 'latin-1', 'cp1252']
        df = None
        
        for encoding in encodings:
            try:
                print(f"Tentando encoding: {encoding}")
                # Lê o arquivo
                df = pd.read_csv(DATA_FILE, delimiter='\t', encoding=encoding, skiprows=2)
                print(f"Sucesso com encoding: {encoding}")
                print(f"Shape do DataFrame: {df.shape}")
                break
            except Exception as e:
                print(f"Erro com encoding {encoding}: {e}")
                continue
        
        if df is None or df.empty:
            print("Não foi possível ler o arquivo com nenhum encoding. Tentando fallback...")
            return carregar_dados_fallback()
        
        # Limpeza dos nomes das colunas
        df.columns = [col.strip() for col in df.columns]
        
        print("Colunas encontradas:", df.columns.tolist())
        
        # Função para converter valores numéricos brasileiros
        def converter_valor_brasileiro(valor):
            if pd.isna(valor) or valor == '' or valor is None:
                return 0.0
            try:
                if isinstance(valor, str):
                    # Remove espaços e converte
                    valor = valor.strip()
                    # Remove pontos de milhar e substitui vírgula decimal por ponto
                    valor = valor.replace('.', '').replace(',', '.')
                return float(valor)
            except ValueError:
                print(f"Erro ao converter valor: '{valor}'")
                return 0.0
        
        # Verifica se as colunas necessárias existem
        colunas_necessarias = ['Util.livre', 'Val.utiliz.livre', 'Material', 'Texto breve material']
        colunas_faltantes = [col for col in colunas_necessarias if col not in df.columns]
        
        if colunas_faltantes:
            print(f"Colunas faltantes: {colunas_faltantes}")
            print("Colunas disponíveis:", df.columns.tolist())
            return pd.DataFrame()
        
        # Conversão de colunas numéricas
        df['Util.livre_convert'] = df['Util.livre'].apply(converter_valor_brasileiro)
        df['Val.utiliz.livre_convert'] = df['Val.utiliz.livre'].apply(converter_valor_brasileiro)
        
        # Remove linhas com valores zero ou inválidos
        df = df[(df['Util.livre_convert'] > 0) & (df['Val.utiliz.livre_convert'] > 0)]
        
        if df.empty:
            print("Nenhum registro válido após filtragem")
            return pd.DataFrame()
        
        # Calcular preço unitário
        df['Preço Unitário'] = df['Val.utiliz.livre_convert'] / df['Util.livre_convert']
        
        print(f"Dados carregados com {len(df)} registros válidos")
        return df
        
    except Exception as e:
        print(f"Erro ao carregar dados: {e}")
        import traceback
        traceback.print_exc()
        return carregar_dados_fallback()

def carregar_dados_fallback():
    '''Método fallback para carregar dados manualmente'''
    try:
        print("Tentando método fallback...")
        # Tenta diferentes encodings no fallback
        encodings = ['utf-16-le', 'utf-8', 'latin-1', 'cp1252']
        lines = None
        for encoding in encodings:
            try:
                with open(DATA_FILE, 'r', encoding=encoding) as file:
                    lines = file.readlines()
                print(f"Fallback leu o arquivo com encoding: {encoding}")
                break
            except Exception as e:
                print(f"Fallback falhou com encoding {encoding}: {e}")
                continue
        
        if lines is None:
            return pd.DataFrame()
        
        # Pular cabeçalhos
        data_lines = lines[2:]
        dados = []
        
        for line in data_lines:
            if line.strip():
                parts = line.split('\t')
                if len(parts) >= 8:
                    dados.append({
                        'Cen.': parts[0].strip(),
                        'Material': parts[1].strip(),
                        'Texto breve material': parts[2].strip(),
                        'Util.livre': parts[7].strip(),
                        'Val.utiliz.livre': parts[12].strip() if len(parts) > 12 else '0'
                    })
        
        df = pd.DataFrame(dados)
        print(f"Fallback carregou {len(df)} registros")
        return df
    except Exception as e:
        print(f"Erro no fallback: {e}")
        return pd.DataFrame()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/materiais')
def listar_materiais():
    df = carregar_dados()
    if df.empty:
        print("DataFrame vazio ao listar materiais")
        return jsonify([])
    
    try:
        materiais = df[['Material', 'Texto breve material']].drop_duplicates().to_dict('records')
        print(f"Encontrados {len(materiais)} materiais")
        return jsonify(materiais)
    except Exception as e:
        print(f"Erro ao listar materiais: {e}")
        return jsonify([])

@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        data = request.json
        material = data['material']
        quantidade = float(data['quantidade'])
        
        print(f"Calculando para material: {material}, quantidade: {quantidade}")
        
        df = carregar_dados()
        if df.empty:
            return jsonify({'error': 'Dados não disponíveis'}), 500
        
        material_data = df[df['Material'] == material]
        if material_data.empty:
            return jsonify({'error': 'Material não encontrado'}), 404
        
        material_data = material_data.iloc[0]
        
        # Usar colunas convertidas se existirem, senão calcular na hora
        if 'Preço Unitário' in material_data:
            preco_unitario = material_data['Preço Unitário']
        else:
            util_livre = float(str(material_data['Util.livre']).replace('.', '').replace(',', '.'))
            val_util = float(str(material_data['Val.utiliz.livre']).replace('.', '').replace(',', '.'))
            preco_unitario = val_util / util_livre if util_livre > 0 else 0
        
        valor_total = preco_unitario * quantidade
        
        return jsonify({
            'preco_unitario': round(preco_unitario, 2),
            'valor_total': round(valor_total, 2)
        })
    except Exception as e:
        print(f"Erro no cálculo: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': 'Erro interno no servidor'}), 500

if __name__ == '__main__':
    print("Iniciando servidor Flask...")
    app.run(debug=True, host='0.0.0.0', port=5000)