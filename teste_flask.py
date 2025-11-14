from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>Simulador de Custos - Funcionando!</h1><p>Flask está rodando corretamente.</p>'

@app.route('/teste')
def teste():
    return '<p>Página de teste funcionando!</p>'

if __name__ == '__main__':
    print('=== SERVIDOR INICIADO ===')
    print('Acesse: http://localhost:5000')
    print('==========================')
    app.run(debug=True, host='0.0.0.0', port=5000)
