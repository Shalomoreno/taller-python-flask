"""
================= Punto 13.  Formularios HTML y metodo POST =================
Los formularios permiten al usuario enviar datos al servidor. Investigue cómo crear un formulario HTML con method="POST", recibir datos en Flask con request.form, y la diferencia entre GET y POST.
¿Por qué investigarlo? El 80% de las aplicaciones web tienen formularios: registro, login, contacto, pedidos. Es fundamental saberlos manejar.

---- Investigación (que es y por qué es importante) ----

# COMO CREAR FORMULARIO HTML CON method="POST"
Un formulario HTML se define con la etiqueta <form>. Para que envíe datos de forma segura e interactiva al servidor, se deben configurar dos atributos:
    - method="POST": Especifica que los datos deben enviarse empaquetados dentro del cuerpo de la petición HTTP, no visibles en la URL.
    - El atributo name: Cada campo de entrada (<input>, <textarea>, etc.) debe tener un atributo name. Este atributo actúa como la "clave" o etiqueta con la que Flask identificará ese dato específico.

# RECIBIR DATOS EN FLASK CON request.form
Para capturar los datos enviados por un formulario POST, Flask proporciona el objeto request (el cual se debe importar desde la librería flask). Cuando la petición llega a la ruta de Python, Flask procesa el cuerpo del mensaje y organiza los datos del formulario en un objeto similar a un diccionario llamado request.form. Es importante porque permite recibir y utilizar la información enviada por el usuario.

# DIFERENCIA ENTRE GET Y POST
Es importante porque cada método tiene un propósito diferente según la acción que realice la aplicación.

| Método | ¿Para qué se utiliza?                                                         |
| ------ | ----------------------------------------------------------------------------- |
| `GET`  | Solicita o consulta información. Los datos viajan en la URL.                  |
| `POST` | Envía información al servidor. Los datos viajan en el cuerpo de la solicitud. |

"""

# ================= EJEMPLOS =================
# Importa 'request' para capturar datos enviados y 'render_template' para cargar el HTML
from flask import Flask, request, render_template
app = Flask(__name__)

# 'methods=["GET", "POST"]' permite que la ruta acepte tanto la carga inicial como el envío de datos
@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    # Evalúa si la petición actual es de tipo POST (es decir, si el usuario envió el formulario)
    if request.method == "POST":
        # 'request.form' extrae el valor del input cuyo atributo 'name' sea igual a "nombre"
        nombre = request.form["nombre"]
        return f"Recibido: {nombre}. Gracias por enviar el formulario."

    # Si la petición es GET, se limita a renderizar la plantilla HTML para mostrar el formulario
    return render_template("formulario.html")

@app.route("/")
def inicio():
    return render_template("formulario.html")

if __name__ == "__main__":
    app.run(debug=True)