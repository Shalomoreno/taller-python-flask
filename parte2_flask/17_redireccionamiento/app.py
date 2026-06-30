"""
================= Punto 17. Redireccionamiento y url_for =================
Flask permite redirigir al usuario a otra ruta con redirect() y generar URLs dinamicas con url_for(). Investigue como usar estas funciones y por que url_for es mejor que escribir URLs manualmente.
¿Por qué investigarlo? Despues de guardar un formulario se redirige al usuario a otra pagina. url_for evita URLs hardcodeadas que se rompen al cambiar rutas.

---- Investigación (que es y por qué es importante) ----

# FUNCIONES redirect() Y GENERAR URLs CON url_for()
Las funciones redirect() y url_for() de Flask (Python) se usan juntas para enviar a un usuario a una página distinta, mientras que url_for() genera la URL exacta basada en el nombre de la función, redirect() envía al navegador a esa dirección, evitando escribir URLs estáticas que podrían romperse. Se usan segun lo que requiera el programa ya sea si se quiere redirigir al usuario a otra función de tu aplicación o si la ruta requiere argumentos. Esto es importante porque permite enviar al usuario automáticamente a otra página después de realizar una acción.  

# POR QUE url_for ES MEJOR QUE ESCRIBIR URLs MANUALMENTE
Porque cuando se escribe una URL manualmente, si la ruta cambia, será necesario modificar todas las partes del código donde se utilizó esa dirección. En cambio, url_for() genera la URL automáticamente a partir del nombre de la función, por lo que si cambia la ruta, solo es necesario actualizarla en un único lugar. Esto es importante porque hace que el código sea más flexible, organizado y fácil de mantener

"""

# ================= EJEMPLOS =================

from flask import Flask, render_template, redirect, url_for, request  # Importa Flask y las funciones necesarias

app = Flask(__name__)  # Crea la aplicación Flask

productos_guardados = ["hii"] # Lista global que simula una base de datos en memoria

@app.route("/")  # Ruta principal de la aplicación
def inicio():# Muestra la página HTML ubicada en la carpeta templates
    return render_template("index.html")

@app.route("/guardar", methods=["POST"])  # Ruta que recibe únicamente solicitudes POST
def guardar():
    # Obtiene el valor del campo "nombre" enviado desde el formulario
    # Si no existe, asigna "producto-sin-nombre"
    nombre = request.form.get("nombre", "producto-sin-nombre")

    # Agrega el nuevo producto a la lista
    productos_guardados.append(nombre)

    # Redirige a la función llamada "mostrar_productos"
    # url_for busca automáticamente la URL asociada a esa función
    return redirect(url_for("mostrar_productos"))

@app.route("/productos")  # Ruta para visualizar los productos almacenados
def mostrar_productos():
    # Devuelve un texto mostrando todos los productos guardados
    return f"Productos guardados: {productos_guardados}"

@app.route("/ir-a-inicio")  # Ruta de ejemplo para probar redirect()
def ir_a_inicio():
    # Redirige automáticamente a la ruta principal
    return redirect(url_for("inicio"))

if __name__ == "__main__":  # Verifica que el archivo se esté ejecutando directamente

    # Inicia el servidor en modo depuración
    app.run(debug=True)