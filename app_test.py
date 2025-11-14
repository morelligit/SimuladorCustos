from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)

print("Flask importado com sucesso!")
print("Aplicativo iniciando...")

@app.route('/')
def index():
    return "<h1>Simulador de Custos - Funcionando!</h1><p>O Flask está rodando corretamente.</p>"

if __name__ == '__main__':
    print("Servidor iniciando na porta 5000...")
    app.run(debug=True, port=5000)
