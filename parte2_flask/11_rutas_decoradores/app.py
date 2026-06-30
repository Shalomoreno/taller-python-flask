"""
================= Punto 11.  Rutas y Decoradores — @app.route =================
Las rutas definen las URLs que responde la aplicación. Investigue cómo funciona el decorador @app.route, cómo definir múltiples rutas, rutas con variables y métodos GET/POST.
¿Por qué investigarlo? Cada pagina o endpoint de un sitio web es una ruta. Sin rutas no hay navegación ni API.

---- Investigación (que es y por qué es importante) ----

# COMO FUNCIONA EL DECORADOR @app.route
El decorador @app.route() se utiliza para asociar una URL con una función de Python, es decir que cuando un usuario visita esa URL en el navegador, Flask ejecuta la función correspondiente y devuelve una respuesta. Es importante porque permite definir qué contenido se mostrará  en la aplicación cuando el usuario acceda a una dirección específica.

# COMO DEFINIR MULTIPLES RUTAS
Para definir múltiples rutas, simplemente se crean nuevas funciones y  se les colocan su propio decorador con la dirección URL correspondiente. También  se puede asignar múltiples rutas a una misma función si se desea que responda a diferentes URLs. Esto es importante porque permite crear diferentes páginas o secciones dentro de una misma aplicación web.

# RUTAS CON VARIABLES
Las rutas pueden recibir datos directamente desde la URL utilizando variables entre los símbolos < >, ya que Flask permite capturar partes de la URL y pasarlas como argumentos a la función de la ruta utilizando la sintaxis <nombre_variable>. Esto es importante porque permite crear páginas dinámicas que cambian según la información recibida en la URL.

# METODOS GET/POST
Por defecto, las rutas de Flask solo responden a peticiones GET. Sin embargo, se puede configurar una ruta para que acepte otros métodos HTTP pasando una lista al parámetro methods=['GET', 'POST'], siendo importante porque permite controlar si una ruta solo consulta información (GET) o también recibe datos enviados por el usuario (POST).
- GET: Se utiliza para solicitar o leer información del servidor (ej. ver una página o buscar un producto). Los datos viajan visibles en la URL.
- POST: Se utiliza para enviar o crear información en el servidor (ej. enviar un formulario de registro o subir una foto). Los datos viajan ocultos y seguros dentro del cuerpo de la petición.

"""

# ================= EJEMPLOS =================
from flask import Flask, request
app = Flask(__name__)

# ---- COMO FUNCIONA EL DECORADOR @app.route ----
@app.route("/")
def inicio(): 
    return "Hola Mundo" 

# ---- COMO DEFINIR MULTIPLES RUTAS ----
@app.route("/inicio")
@app.route("/home")  # Redirige ambas URLs a la misma función
def home():
    return "Bienvenido a la página de inicio"

@app.route("/contacto")
def contacto():
    return "Página de contacto"

# ---- RUTAS CON VARIABLES ----
@app.route("/usuario/<nombre>")
def usuario(nombre):
    return f"Hola {nombre}" # Si el usuario visita "/usuario/Carlos" la respuesta sería "Hola Carlos"

# ---- METODOS GET/POST ----
@app.route("/saludo", methods=["GET", "POST"]) # indica que la ruta acepta los métodos GET y POST.
def saludo():

    if request.method == "POST": # verifica si el usuario envió el formulario.
        nombre = request.form.get("nombre") # obtiene el valor escrito en el campo nombre.
        return f"Hola, {nombre}"

    # Si el usuario solo entra a la URL, se muestra el formulario
    return """
    <form method="POST">
        Nombre: <input type="text" name="nombre">
        <input type="submit" value="Enviar">
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)