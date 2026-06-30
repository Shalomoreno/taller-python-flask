"""
================= Punto 19. Sesiones en Flask — flask.session =================
Las sesiones permiten guardar informacion del usuario entre solicitudes HTTP. Investigue como configurar SECRET_KEY, usar session para guardar y leer datos, y como cerrar sesion.
¿Por qué investigarlo? El login de cualquier aplicacion usa sesiones. Sin sesiones no hay usuarios autenticados, carritos de compra ni personalizacion.

---- Investigación (que es y por qué es importante) ----

# COMO CONFIGURAR SECRET_KEY
Para configurar una SECRET_KEY en Flask, se asigna una clave secreta a la configuración de la aplicación mediante app.config["SECRET_KEY"]. Esta clave debe ser única y difícil de adivinar, ya que se utiliza para proteger la información almacenada en las sesiones. Es importante porque protege los datos de las sesiones y evita que puedan ser modificados por personas no autorizadas.

# USAR SESSION PARA GUARDAR Y LEER DATOS
El objeto session permite almacenar información del usuario para que pueda utilizarse en diferentes solicitudes de la aplicación. Para guardar un dato se asigna un valor a una clave y para leerlo se accede a esa misma clave. Es importante porque permite recordar información del usuario mientras navega por la aplicación, como su nombre o si ha iniciado sesión.

# COMO CERRAR SECCION
Para cerrar una sesión en Flask se eliminan los datos almacenados en session. Esto puede hacerse eliminando un dato específico con session.pop() o borrando toda la sesión con session.clear(). Es importante porque permite finalizar la sesión del usuario y eliminar la información almacenada, evitando que otras personas accedan a sus datos desde el mismo navegador.

"""

# ================= EJEMPLOS =================

from flask import Flask, render_template, session, redirect, url_for  # Importa las herramientas necesarias

app = Flask(__name__)  # Crea la aplicación Flask
app.secret_key = "clave_secreta_sena_2025"  # Clave para manejar la sesión

@app.route("/")  # Ruta principal
def inicio():
    usuario = session.get("usuario", "Invitado")  # Obtiene el usuario de la sesión
    return render_template("index.html", usuario=usuario)  # Envía el usuario al HTML

@app.route("/login")  # Ruta para iniciar sesión
def login():
    session["usuario"] = "mairon"  # Guarda el usuario en la sesión
    return redirect(url_for("inicio"))  # Regresa al inicio

@app.route("/logout")  # Ruta para cerrar sesión
def logout():
    session.pop("usuario", None)  # Elimina el usuario de la sesión
    return redirect(url_for("inicio"))  # Regresa al inicio

if __name__ == "__main__":
    app.run(debug=True)  # Ejecuta la aplicación
