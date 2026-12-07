# Examen 3 - API RESTful con Python y Flask


## Ejecución

El proyecto usa dos servidores, uno por puerto según lo pide el enunciado. Cada uno se ejecuta en su propia terminal:

```powershell
.\.venv\Scripts\python.exe app.py
```

```powershell
.\.venv\Scripts\python.exe app_entero.py
```

- `app.py` sirve las rutas en el puerto 5001.
- `app_entero.py` sirve la ruta `/entero` en el puerto 5005.

## Orden de prueba

1. `GET http://127.0.0.1:5001/estudiante`
2. `POST http://127.0.0.1:5001/datos` con el JSON de ejemplo
3. `GET http://127.0.0.1:5001/estadisticas`
4. `GET http://127.0.0.1:5001/elevar`
5. `GET http://127.0.0.1:5001/elevar/3`
6. `GET http://127.0.0.1:5005/entero/2`
7. `GET http://127.0.0.1:5005/entero/5` (debe responder error 400)

