import os
from flask import Flask, request

app = Flask(__name__)

# Endpoint donde el payload pide comandos
@app.route('/comando', methods=['GET'])
def get_command():
    # Puedes cambiar este comando dinámicamente
    # Por ahora devolvemos un comando de ejemplo
    return 'whoami'

# Endpoint donde el payload envía las respuestas
@app.route('/respuesta', methods=['POST'])
def post_response():
    data = request.get_data(as_text=True)
    print(f"[+] Respuesta recibida:\n{data}")
    return 'OK', 200

# Ruta de prueba para verificar que el servidor funciona
@app.route('/')
def index():
    return 'C2 Server Online - Demostración Feria de Ciberseguridad'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)