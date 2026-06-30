"""
================= Punto 10.  Primera aplicacion Flask — app.py y servidor de desarrollo =================
Una aplicación Flask básica necesita pocas líneas para funcionar. Investigue cómo crear el objeto app, definir una ruta raiz y ejecutar el servidor de desarrollo con debug=True.
¿Por qué investigarlo? El "Hola Mundo" de Flask es el primer paso. Entender cómo arrancar el servidor y ver resultados en el navegador motiva el aprendizaje.

---- Investigación (que es y por qué es importante) ----

# COMO CREAR EL OBJETO APP
Para iniciar cualquier aplicación en Flask, lo primero  se debe hacer es crear una instancia de la clase Flask. La sintaxis estándar es app = Flask(__name__). El argumento __name__ es una variable especial de Python que le dice a Flask en qué módulo o archivo se está ejecutando. Gracias a esto, Flask sabe dónde buscar archivos importantes, como las plantillas HTML (carpeta templates) o los archivos de diseño CSS (carpeta static).

# DEFINIR UNA RUTA RAIZ
En Flask, las rutas se definen utilizando decoradores, se utiliza el decorador @app.route("/"), que vincula una URL específica con una función de Python, ya que cuando el usuario escribe esa URL en su navegador, Flask intercepta la petición y ejecuta la función que está justo abajo. La cadena de texto (o código HTML) que esa función devuelva con un return es lo que el usuario verá en su pantalla. El símbolo "/" representa la página de inicio (la raíz del sitio).

# EJECUTAR EL SERVIDOR DE DESARROLLO CON debug=True.
Para que la aplicación web funcione, Python debe activar un servidor web local  y que escuche las peticiones de los usuarios. Esto se logra con app.run(). Al pasarle el parámetro debug=True, se encende el modo de depuración, el cual activa dos herramientas para el desarrollo:
     - Reiniciador automático (Auto-reload): El servidor detecta si se guarda cambios en el código y se reinicia solo en un milisegundo
     - Depurador interactivo (Interactive Debugger): Si el código tiene un error y la app se rompe, en lugar de congelarse, muestra una página web especial con el error detallado y una consola para probar código en vivo.
"""

# ================= EJEMPLOS =================

# ---- CODIGO (App.py) ----
# Importamos la clase Flask
from flask import Flask

# 1. Creamos el objeto principal de la aplicación
app = Flask(__name__)

# 2. Definimos la ruta raíz (Página de inicio)
@app.route("/")
def hola_mundo():
    # Lo que retorne esta función es lo que el navegador renderizará
    return """
    <h1>MUNDO</h1>
    <p>HOLAAMUNFO.</p>
    """

# 3. Ejecutamos el servidor de desarrollo local
if __name__ == "__main__":
    # debug=True activa el reinicio automático y la pantalla de errores
    app.run(debug=True)
