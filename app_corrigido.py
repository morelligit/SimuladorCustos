from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Dados de exemplo
dados_exemplo = [
    {'Material': '1010000036', 'Texto breve material': 'MAP 11-52-00', 'Preço Unitário': 4105.50},
    {'Material': '1010000037', 'Texto breve material': 'MAP 10-40-00', 'Preço Unitário': 4000.00},
    {'Material': '1010000038', 'Texto breve material': 'UREIA', 'Preço Unitário': 3000.00},
    {'Material': '1010000039', 'Texto breve material': 'CLORETO DE POTÁSSIO', 'Preço Unitário': 2800.00},
    {'Material': '1010000040', 'Texto breve material': 'SUPERFOSFATO SIMPLES', 'Preço Unitário': 1500.00},
    {'Material': '1010000041', 'Texto breve material': 'SUPERFOSFATO TRIPLO', 'Preço Unitário': 2200.00},
    {'Material': '1010000042', 'Texto breve material': 'SULFATO DE AMÔNIO', 'Preço Unitário': 1200.00},
    {'Material': '1010000043', 'Texto breve material': 'NITRATO DE AMÔNIO', 'Preço Unitário': 1800.00},
    {'Material': '1010000044', 'Texto breve material': 'FOSFATO MONOAMÔNICO', 'Preço Unitário': 3200.00},
    {'Material': '1010000045', 'Texto breve material': 'FOSFATO DIAMÔNICO', 'Preço Unitário': 3500.00}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/materiais')
def listar_materiais():
    print("🔍 API /materiais foi chamada")
    try:
        materiais = [{'Material': item['Material'], 'Texto breve material': item['Texto breve material']} for item in dados_exemplo]
        print(f"✅ Retornando {len(materiais)} materiais")
        return jsonify(materiais)
    except Exception as e:
        print(f"❌ Erro em /materiais: {e}")
        return jsonify([])

@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        data = request.json
        material = data['material']
        quantidade = float(data['quantidade'])
        print(f"🧮 Calculando: material {material}, quantidade {quantidade}")
        
        material_data = next((item for item in dados_exemplo if item['Material'] == material), None)
        
        if not material_data:
            return jsonify({'error': 'Material não encontrado'}), 404
        
        preco_unitario = material_data['Preço Unitário']
        valor_total = preco_unitario * quantidade
        
        return jsonify({
            'preco_unitario': round(preco_unitario, 2),
            'valor_total': round(valor_total, 2)
        })
    except Exception as e:
        print(f"❌ Erro em /calcular: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print('=== LISTA TÉCNICA - SIMULADOR DE CUSTOS ===')
    print('✅ Servidor iniciado em: http://localhost:5000')
    print('📊 10 materiais de exemplo carregados')
    print('📋 10 linhas disponíveis na lista técnica')
    print('===========================')
    app.run(debug=True, host='0.0.0.0', port=5000)
