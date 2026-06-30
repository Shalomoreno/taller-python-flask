"""
================= Punto 20. API REST con Flask — respuestas JSON =================
Flask puede actuar como backend de una API que responde en formato JSON. Investigue como usar jsonify(), como definir endpoints que devuelven JSON, y como probarlos con Postman o el navegador.
¿Por qué investigarlo? Las APIs REST son el corazon del desarrollo web moderno. Apps moviles, frontends en React, y otros servicios consumen APIs JSON.

---- Investigación (que es y por qué es importante) ----

# COMO USAR jsonify()
La función jsonify() es una función que se importa desde la librería flask. Su trabajo es tomar un tipo de dato nativo de Python (como un diccionario, una lista o una tupla) y transformarlo en una cadena de texto con formato JSON estándar. Es importante porque permite enviar datos en formato JSON, el estándar utilizado por la mayoría de las APIs.

# COMO DEFINIR ENDPOINTS QUE DEVUELVEN JSON
Un endpoint es simplemente una ruta de tu servidor diseñada específicamente para intercambiar datos. Para definirlo, se usa el decorador @app.route común, pero en lugar de retornar un render_template(), se retorna el resultado de jsonify(). Es importante porque permite que otras aplicaciones reciban información de forma organizada.

# COMO PROBARLOS CON Postman O EL NAVEGADOR
Los endpoints pueden probarse escribiendo su dirección en un navegador (si utilizan el método GET) o utilizando herramientas como Postman, que permiten enviar solicitudes HTTP y ver la respuesta en formato JSON. Es importante porque permite comprobar que la API funciona correctamente y verificar las respuestas que reciben otras aplicaciones.
EJ:
    Si el servidor está ejecutándose en:
        http://127.0.0.1:5000/producto

    Al abrir esa dirección en el navegador o en Postman, se obtiene una respuesta como:
    {
    "id": 1,
    "nombre": "Laptop",
    "precio": 2500
    }

"""

# ================= EJEMPLOS =================

from flask import Flask, jsonify, render_template  # Importa Flask, jsonify y render_template
app = Flask(__name__)  # Crea la aplicación Flask

# Lista que simula una base de datos
productos_bd = [
    {"id": 1, "nombre": "Laptop", "precio": 2500000},
    {"id": 2, "nombre": "Mouse", "precio": 45000},
    {"id": 3, "nombre": "Teclado", "precio": 80000},
]

@app.route("/")  # Ruta principal
def inicio():
    return render_template("index.html")  # Muestra la página principal

@app.route("/api/productos")  # Devuelve todos los productos
def productos():
    return jsonify(productos_bd)

@app.route("/api/productos/<int:id_producto>")  # Devuelve un producto por su ID
def producto_por_id(id_producto):
    encontrado = next((p for p in productos_bd if p["id"] == id_producto), None)  # Busca el producto

    if encontrado is None:  # Si no existe
        return jsonify({"error": "Producto no encontrado"}), 404

    return jsonify(encontrado)  # Devuelve el producto

@app.route("/api/salud")  # Estado de la API
def salud():
    return jsonify({"estado": "OK", "version": "1.0"})

if __name__ == "__main__":  # Ejecuta la aplicación
    app.run(debug=True)