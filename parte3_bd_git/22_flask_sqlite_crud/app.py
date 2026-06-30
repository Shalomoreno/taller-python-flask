"""
================= Punto 22. Integracion Flask + SQLite — CRUD basico =================
Investigue como conectar Flask con SQLite para hacer las operaciones CRUD (Crear, Leer, Actualizar, Eliminar). Aprenda a abrir la conexion en cada solicitud y cerrarla al final.
¿Por qué investigarlo? La combinacion Flask + SQLite es suficiente para muchos proyectos reales. Permite persistir datos de formularios, usuarios y contenidos.

---- Investigación (que es y por qué es importante) ----

# COMO CONECTAR FLASK CON SQLite PARA LAS OPERACIONES CRUD
Flask se puede conectar con SQLite utilizando el módulo sqlite3, que ya viene incluido en Python. Primero se importa el módulo, luego se crea una conexión con la base de datos usando sqlite3.connect(). Después se crea un cursor, que es el encargado de ejecutar las consultas SQL. Con esta conexión es posible realizar las operaciones CRUD. Esta conexión permite que la información que ingresan los usuarios en un formulario no se pierda al cerrar la aplicación, sino que quede guardada en la base de datos. Es importante porque hace posible que una aplicación web almacene información de manera permanente

# COMO ABRIR LA CONEXION EN CADA SOLICITUD
En Flask es recomendable abrir una nueva conexión cada vez que llega una solicitud del usuario. Esto significa que cuando alguien entra a una página o envía un formulario, la aplicación crea una conexión exclusiva para esa petición. Normalmente se utiliza el objeto g de Flask para guardar la conexión durante esa solicitud. Si la conexión aún no existe, se crea; si ya existe, se reutiliza hasta terminar la petición. Es importante porque abrir una conexión por cada solicitud evita que varias personas compartan la misma conexión al mismo tiempo, reduce errores y hace que la aplicación sea más segura y organizada

# COMO CERRARLA AL FINAL
Cuando Flask termina de atender la solicitud del usuario, la conexión debe cerrarse utilizando close(). Generalmente esto se hace con el decorador @app.teardown_appcontext, el cual se ejecuta automáticamente al finalizar cada petición. Cerrar la conexión libera la memoria y los recursos utilizados por la base de datos. Es importante porque evita que queden conexiones abiertas innecesariamente.

"""

# ================= EJEMPLOS =================
from flask import Flask, render_template, g
import sqlite3

app = Flask(__name__)  # Crea la aplicación Flask

DATABASE = "mi_estudio.db"  # Nombre de la base de datos

# -------------------------
# Abrir la conexión
# -------------------------
def get_db():
    if "db" not in g:  # Verifica si ya existe una conexión
        g.db = sqlite3.connect(DATABASE)  # Abre la conexión
        g.db.row_factory = sqlite3.Row  # Permite acceder por nombre de columna
    return g.db  # Devuelve la conexión

# -------------------------
# Cerrar la conexión
# -------------------------
@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)  # Obtiene la conexión
    if db is not None:
        db.close()  # Cierra la conexión

# -------------------------
# Página principal
# -------------------------
@app.route("/")
def inicio():
    return render_template("index.html")  # Muestra el HTML

# -------------------------
# Crear la tabla
# -------------------------
@app.route("/crear_tabla")
def crear_tabla():
    db = get_db()  # Obtiene la conexión

    db.execute(""" CREATE TABLE IF NOT EXISTS estudiantes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        curso TEXT
        )
    """)  # Crea la tabla
    db.commit()  # Guarda los cambios
    return "Tabla creada."

# -------------------------
# CREATE - Agregar datos
# -------------------------
@app.route("/agregar")
def agregar():
    db = get_db()  # Obtiene la conexión
    db.execute( "INSERT INTO estudiantes(nombre, curso) VALUES (?, ?)", ("Juan", "Python"))  # Inserta un registro
    db.commit()  # Guarda los cambios
    return "Estudiante agregado."

# -------------------------
# READ - Leer datos
# -------------------------
@app.route("/listar")
def listar():
    db = get_db()  # Obtiene la conexión
    estudiantes = db.execute("SELECT * FROM estudiantes").fetchall()  # Consulta los datos
    resultado = ""

    for e in estudiantes:
        resultado += f"{e['id']} - {e['nombre']} - {e['curso']}<br>"  # Muestra cada registro
    return resultado

# -------------------------
# UPDATE - Actualizar datos
# -------------------------
@app.route("/actualizar/<int:id>")
def actualizar(id):
    db = get_db()  # Obtiene la conexión
    db.execute( "UPDATE estudiantes SET curso=? WHERE id=?",("Flask", id))  # Actualiza el curso
    db.commit()  # Guarda los cambios
    return "Registro actualizado."

# -------------------------
# DELETE - Eliminar datos
# -------------------------
@app.route("/eliminar/<int:id>")
def eliminar(id):
    db = get_db()  # Obtiene la conexión
    db.execute("DELETE FROM estudiantes WHERE id=?",(id,))  # Elimina el registro
    db.commit()  # Guarda los cambios
    return "Registro eliminado."

if __name__ == "__main__":
    app.run(debug=True)  # Ejecuta la aplicación