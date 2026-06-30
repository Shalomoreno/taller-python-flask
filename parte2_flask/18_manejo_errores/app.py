"""
================= Punto 18. Manejo de errores — 404 y 500 =================
Flask permite personalizar las paginas de error. Investigue el decorador @app.errorhandler, como crear paginas de error 404 (no encontrado) y 500 (error del servidor), y como registrarlos.
¿Por qué investigarlo? Una aplicacion profesional nunca muestra errores tecnicos al usuario. Las paginas de error personalizadas mejoran la experiencia.

---- Investigación (que es y por qué es importante) ----

# DECORADOR @app.errorhandler
El decorador @app.errorhandler() se utiliza en Flask para registrar una función que se activará automáticamente cada vez que la aplicación lance un error HTTP específico. A diferencia de una ruta común, la función decorada con @app.errorhandler debe aceptar obligatoriamente un argumento, el cual contiene los detalles técnicos de la excepción, y debe retornar tanto la plantilla visual como el código de estado HTTP correcto al final. Es importante porque permite mostrar mensajes de error personalizados en lugar de los predeterminados de Flask.

# COMO CREAR PAGINAS DE ERROR 404 (no encontrado) Y 500 (error del servidor) Y COMO REGISTRARLOS
Las páginas de error se crean utilizando el decorador @app.errorhandler(). Dentro del decorador se indica el código del error (404 o 500) y se define una función que devuelve el mensaje o la plantilla HTML que se mostrará al usuario. Al usar este decorador, Flask registra automáticamente el manejador de errores, por lo que no es necesario realizar ningún registro adicional. Es importante porque permite mostrar páginas de error personalizadas y hacer que Flask las utilice automáticamente cuando ocurra un error, mejorando la experiencia del usuario y la presentación de la aplicación.

"""

# ================= EJEMPLOS =================

from flask import Flask, render_template  # Importa Flask y render_template

app = Flask(__name__)  # Crea la aplicación Flask

@app.route("/")  # Ruta principal
def inicio():
    return "Pagina de inicio. Visite una ruta que no existe para ver el error 404."  # Mensaje de inicio

@app.route("/forzar-error")  # Ruta para provocar un error
def forzar_error():
    """Genera un error 500."""
    return 1 / 0  # División por cero

@app.errorhandler(404)  # Maneja el error 404
def pagina_no_encontrada(error):
    return render_template("404.html"), 404  # Muestra la página 404

@app.errorhandler(500)  # Maneja el error 500
def error_servidor(error):
    return render_template("500.html"), 500  # Muestra la página 500

if __name__ == "__main__":  # Ejecuta la aplicación
    app.run(debug=False)  # Desactiva el modo debug
