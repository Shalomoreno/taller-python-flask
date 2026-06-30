"""
================= Punto 12.  Plantillas HTML con Jinja2 =================
Flask usa Jinja2 para combinar HTML con datos de Python. Investigue cómo crear la carpeta templates, usar render_template(), y la sintaxis Jinja2: {{ variable }}, {% if %}, {% for %}.
¿Por qué investigarlo? Separar la logica de Python del diseño HTML es una buena practica profesional. Jinja2 hace las paginas dinamicas.

---- Investigación (que es y por qué es importante) ----

# CÓMO CREAR LA CARPETA TEMPLATES
Para crear una carpeta llamada templates en Visual Studio Code, simplemente se hace clic derecho en el panel del explorador de archivos, se selecciona Nueva Carpeta (o usa el ícono de carpeta en la barra lateral) y se nómbra. Además resulta que en Flask, por defecto está programado para buscar todos los archivos HTML en una carpeta específica, y esta tiene que estar llamada obligatoriamente templates (en plural y minúsculas), la cual debe residir en la raíz del proyecto al mismo nivel que el archivo app.py. Es importante porque permite organizar las páginas HTML separándolas del código Python.
EJ: proyecto/
        - templates
        - app.py

# COMO USAR render_template()
La función render_template('nombre_archivo.html') se importa en Flask para cargar archivos HTML desde la carpeta templates y enviarlos al navegador, esto no solo lee el archivo, sino que permite pasar variables desde Python hacia la plantilla mediante argumentos clave-valor. Es importante porque permite mostrar páginas HTML dinámicas en lugar de escribir el código HTML directamente en Python.

# SINTAXIS Jinja2 {{ variable }}, {% if %}, {% for %}
En Jinja2, las llaves dobles {{ ... }} se conocen como bloques de expresión o de impresión. Se utilizan exclusivamente para "imprimir" el valor de una variable, el resultado de una operación matemática o el retorno de una función directamente dentro del texto HTML. Esto es importante porque permite mostrar información dinámica en las páginas web
Para la estructura {% if %}, esta permite mostrar contenido dependiendo de una condición. Esta es importante porque permite que una página muestre contenido diferente según las condiciones. Por otro lado la estructura {% for %} se utiliza para recorrer listas u otras colecciones de datos
Hay que tener en cuenta que unaa regla estricta de Jinja2 es que, al no depender de la indentación de Python, todos los bloques de control deben cerrarse explícitamente usando {% endif %} o {% endfor %}.

"""

# ================= EJEMPLOS =================
from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")  # Define la ruta principal
def inicio():
    productos = ["Laptop", "Mouse", "Teclado"]  # Crea una lista de productos
    
    return render_template("inicio.html", lista=productos, total=len(productos)) # Envía la lista y la cantidad de productos al archivo HTML con render_template

if __name__ == "__main__":  # Verifica si este archivo es el principal
    app.run(debug=True)  # Inicia el servidor en modo depuración