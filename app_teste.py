from flask import Flask, render_template

app = Flask(__name__)

@app.route('/teste')
def teste():
    return render_template('teste.html')

if __name__ == '__main__':
    print('=== TESTE SIMPLES ===')
    print('Acesse: http://localhost:5000/teste')
    print('=====================')
    app.run(debug=True, host='0.0.0.0', port=5000)
