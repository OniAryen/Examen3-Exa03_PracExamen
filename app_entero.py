"""
Servicio independiente de rangos de enteros - Examen 3 (ITI-321 Programación II)

Contiene solo la ruta del enunciado para el puerto 5005:

    GET /entero/<n_bytes>   Rangos con signo y sin signo para 1 a 4 bytes.

La misma ruta también existe en app.py (puerto 5001). Este archivo es para
seguir la URL exacta del enunciado: http://10.236.2.142:5005/entero/2

Ejecución:
    python app_entero.py    Inicia el servidor en http://127.0.0.1:5005
"""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/entero/<int:n_bytes>', methods=['GET'])
def get_entero(n_bytes):
    """
    Calcula el rango de valores de un entero según la cantidad de bytes.

    Acepta de 1 a 4 bytes (8, 16, 24 o 32 bits). Para n bits:
        con signo: -(2^(n-1)) hasta 2^(n-1) - 1
        sin signo: 0 hasta 2^n - 1
    Responde 400 si los bytes están fuera del rango permitido.
    """
    if n_bytes < 1 or n_bytes > 4:
        return jsonify({
            "error": "El número de bytes debe estar entre 1 y 4."
        }), 400

    n_bits = n_bytes * 8
    sin_signo_max = (2 ** n_bits) - 1
    con_signo_min = -(2 ** (n_bits - 1))
    con_signo_max = (2 ** (n_bits - 1)) - 1

    respuesta = {
        "resultado": {
            "con_signo": f"{con_signo_min} hasta {con_signo_max}",
            "sin_signo": f"0 hasta el {sin_signo_max}",
            "n_bits": n_bits
        },
        "status_code": 200,
        "status_message": "OK"
    }
    return jsonify(respuesta), 200


# Punto de entrada: inicia el servidor de desarrollo en el puerto 5005.
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005, debug=True)
