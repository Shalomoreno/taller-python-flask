import os
import sqlite3

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "contactos.db")


def obtener_conexion():
    """Crea la carpeta database/ si no existe y devuelve una conexion a SQLite."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # permite acceder a las columnas por nombre
    return conn


def inicializar_bd():
    """Crea la tabla 'contactos' si todavia no existe (no borra datos existentes)."""
    conn = obtener_conexion()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contactos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            correo TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    """Leer (READ): muestra todos los contactos guardados."""
    conn = obtener_conexion()
    contactos = conn.execute("SELECT * FROM contactos ORDER BY nombre").fetchall()
    conn.close()
    return render_template("index.html", contactos=contactos, termino="")


@app.route("/agregar", methods=["POST"])
def agregar():
    """Crear (CREATE): inserta un nuevo contacto desde el formulario."""
    nombre = request.form.get("nombre", "").strip()
    telefono = request.form.get("telefono", "").strip()
    correo = request.form.get("correo", "").strip()

    if nombre:  # validacion minima: el nombre es obligatorio
        conn = obtener_conexion()
        conn.execute(
            "INSERT INTO contactos (nombre, telefono, correo) VALUES (?, ?, ?)",
            (nombre, telefono, correo),
        )
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/eliminar/<int:contacto_id>")
def eliminar(contacto_id):
    """Eliminar (DELETE): borra un contacto segun su id (variable de ruta tipo int)."""
    conn = obtener_conexion()
    conn.execute("DELETE FROM contactos WHERE id = ?", (contacto_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


@app.route("/buscar")
def buscar():
    """Buscar: filtra contactos por nombre usando un parametro de consulta (?q=...)."""
    termino = request.args.get("q", "").strip()
    conn = obtener_conexion()
    if termino:
        contactos = conn.execute(
            "SELECT * FROM contactos WHERE nombre LIKE ? ORDER BY nombre",
            (f"%{termino}%",),
        ).fetchall()
    else:
        contactos = conn.execute("SELECT * FROM contactos ORDER BY nombre").fetchall()
    conn.close()
    return render_template("index.html", contactos=contactos, termino=termino)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return "Pagina no encontrada (Error 404)", 404


if __name__ == "__main__":
    inicializar_bd()
    app.run(debug=True)
