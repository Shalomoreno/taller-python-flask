"""
================= Punto 15. Archivos estaticos — CSS, JS e imagenes =================
Flask sirve archivos estaticos desde la carpeta static. Investigue como organizar la carpeta static, referenciar archivos CSS en templates con url_for(), y cargar imagenes.
¿Por qué investigarlo? Todo sitio web real tiene estilos CSS e imagenes. Saber organizarlos en Flask es clave para desarrollar interfaces profesionales.

---- Investigación (que es y por qué es importante) ----

# COMO ORGANIZAR LA CARPETA STATIC
La carpeta static es el directorio donde Flask almacena los archivos estáticos de la aplicación, como hojas de estilo (CSS), archivos JavaScript (JS) e imágenes. Es importante porque mantiene organizados los archivos que no cambian y que son utilizados por las páginas web. Esta se organiza de la siguiente manera:
EJ: proyecto/
        - templates/
            - indes.html
        - app.py
        - static/
            - css/
                - styles.css
            - js/
                script.js
            - img/
                logo.png

# REFERENCIAR ARCHIVOS CSS EN TEMPLATES CON url_for()
Para enlazar un archivo CSS en lugar de escribir rutas en el HTML como href="../static/css/estilos.css". Flask exige el uso de la función  url_for()  desde una plantilla HTML. Esto es importante porque permite que Flask encuentre correctamente los archivos CSS sin importar dónde se ejecute la aplicación.
EJ: <link rel="stylesheet" href="{{ url_for('static', filename='css/estilos.css') }}">

# CARGAR IMAGENES
De igual modo, las imágenes también se cargan utilizando url_for(). Esto es importante porque permite mostrar imágenes de forma correcta dentro de la aplicación web.
EJ: <img src="{{ url_for('static', filename='img/logo.png') }}" alt="Logo">

"""

# ================= EJEMPLOS =================

from flask import Flask, render_template  # Importa Flask y la función para renderizar archivos HTML
app = Flask(__name__)  # Crea la instancia principal de la aplicación Flask

@app.route("/")  # Define la ruta raíz (la página de inicio) del sitio web
def inicio():  # Función que se activa automáticamente al visitar la ruta raíz
    return render_template( "base.html")  # Busca y carga el archivo 'base.html' desde la carpeta 'templates'

if __name__ == "__main__":
    app.run( debug=True)  # Arranca el servidor local con recarga automática para desarrollo