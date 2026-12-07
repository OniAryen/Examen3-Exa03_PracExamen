"""
API RESTful - Examen 3 (ITI-321 Programación II)

Microservicio en Flask con las siguientes rutas:

    GET  /estudiante        Devuelve los datos del estudiante.
    POST /datos             Recibe valores numéricos y los almacena en memoria.
    GET  /estadisticas      Calcula cantidad, suma, promedio, mayor y menor de los datos guardados.
    GET  /elevar            Eleva cada valor al cuadrado (exponente por defecto: 2).
    GET  /elevar/<exp>      Eleva cada valor al exponente indicado en la URL.

La ruta /entero está en app_entero.py (puerto 5005), según el enunciado.

Ejecución:
    python app.py           Inicia el servidor en http://127.0.0.1:5001
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Almacén en memoria con los valores enviados en el último POST /datos.
# Se inicializa vacío para que las rutas que lo usan respondan 404 si aún no hay datos.
datos_almacenados = {}


@app.route('/estudiante', methods=['GET'])
def get_estudiante():
    """Devuelve los datos del estudiante con código 200."""
    respuesta = {
        "datos": {
            "estudiante": {
                "apellidos": "Prendas Parajeles",
                "celular": 86143057,
                "email": "prendassebas@gmail.com",
                "id": 605090747,
                "nivel": "Bot",
                "nombre": "Sebastián",
            },
            "status_code": 200,
            "status_message": "OK"
        }
    }
    return jsonify(respuesta), 200


@app.route('/datos', methods=['POST'])
def post_datos():
    """
    Recibe un JSON con valores numéricos y reemplaza los datos almacenados.

    Solo se guardan los valores de tipo int o float; los demás campos se ignoran.
    Responde 201 con la cantidad de valores guardados, o 400 si no hay cuerpo JSON.
    """
    global datos_almacenados

    cuerpo = request.get_json()

    if not cuerpo:
        return jsonify({
            "error": "Se requiere un cuerpo JSON con valores numéricos"
        }), 400

    # Filtra solo los valores numéricos del cuerpo recibido.
    datos_almacenados = {k: v for k, v in cuerpo.items() if isinstance(v, (int, float))}
    n_valores = len(datos_almacenados)

    respuesta = {
        "resultado": {
            "datos": {
                "nValores": n_valores
            },
            "status_code": 201,
            "status_message": "Data created"
        }
    }
    return jsonify(respuesta), 201


@app.route('/estadisticas', methods=['GET'])
def get_estadisticas():
    """
    Calcula estadísticas sobre los datos almacenados.

    Devuelve cantidad de valores (nValores), suma, promedio (redondeado a 10 decimales),
    mayor y menor. Responde 404 si no hay datos guardados.
    """
    if not datos_almacenados:
        return jsonify({
            "error": "No hay datos almacenados. Use POST /datos primero."
        }), 404

    valores = list(datos_almacenados.values())
    n = len(valores)
    suma = sum(valores)
    mayor = max(valores)
    menor = min(valores)
    prom = round(suma / n, 10)

    respuesta = {
        "resultado": {
            "datos": datos_almacenados,
            "estadisticas": {
                "mayor": mayor,
                "menor": menor,
                "nValores": n,
                "promedio": prom,
                "suma": suma
            },
            "status_code": 200,
            "status_message": "OK"
        }
    }
    return jsonify(respuesta), 200


@app.route('/elevar', defaults={'exp': 2}, methods=['GET'])
@app.route('/elevar/<int:exp>', methods=['GET'])
def get_elevar(exp):
    """
    Eleva cada valor almacenado a la potencia `exp`.

    Si no se indica exponente en la URL, se usa 2 (cuadrado).
    Responde 404 si no hay datos guardados.
    """
    if not datos_almacenados:
        return jsonify({
            "error": "No hay datos almacenados. Use POST /datos primero."
        }), 404

    elevados = {k: v ** exp for k, v in datos_almacenados.items()}

    respuesta = {
        "resultado": {
            "d_elevados": elevados,
            "d_originales": datos_almacenados,
            "status_code": 200,
            "status_message": "OK"
        }
    }
    return jsonify(respuesta), 200


# Punto de entrada: inicia el servidor de desarrollo en el puerto 5001.
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
