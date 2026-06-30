"""
================= Punto 21. SQLite con Python — sqlite3 =================
SQLite es una base de datos liviana que no necesita servidor. Investigue como importar el modulo sqlite3, crear una conexion, ejecutar CREATE TABLE, INSERT, SELECT y cerrar la conexion.
¿Por qué investigarlo? Guardar datos en archivos de texto es limitado. SQLite permite persistencia real de datos sin instalar un servidor de base de datos.

---- Investigación (que es y por qué es importante) ----
# COMO IMPORTAR EL MODULO sqlite3
El módulo sqlite3 se importa utilizando la instrucción import, lo que permite trabajar con bases de datos SQLite desde Python. sqlite3 es una librería que viene integrada por defecto en la instalación estándar de Python, lo que quiere decir que no requiere instalar ningún paquete externo mediante pip. Es importante porque permite acceder a la base de datos para guardar, consultar o modificar información.
EJ: import sqlite3

# COMO CREAR UNA CONEXION
Para conectarse a una base de datos se utiliza la función sqlite3.connect(), si por ejemplo la base de datos no existe, SQLite la crea automáticamente. Ademas para poder ejecutar comandos SQL a través de esta conexión, es necesario crear un objeto intermedio llamado Cursor invocando al método .cursor(). Es importante porque permite acceder a la base de datos para guardar, consultar o modificar información.

# COMO EJECUTAR CREATE TABLE, INSERT Y SELECT
Las instrucciones SQL se ejecutan utilizando un cursor con el método cursor.execute("Comando SQL"), que permite enviar consultas a la base de datos.

| Instrucción    | ¿Cómo se ejecuta?                                                                              | ¿Qué hace?                                           |
| -------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| `CREATE TABLE` | `cursor.execute("CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY, nombre TEXT)")` | Crea una tabla en la base de datos si aún no existe. |
| `INSERT`       | `cursor.execute("INSERT INTO productos (nombre) VALUES ('Laptop')")`                           | Inserta un nuevo registro en la tabla.               |
| `SELECT`       | `cursor.execute("SELECT * FROM productos")`                                                    | Consulta los registros almacenados en la tabla.      |

# COMO CERRAR LA CONEXION
Una vez que se han terminado de realizar todas las operaciones de lectura y escritura, se cierra la conexion cerrando el cursor mediante los métodos close()
EJ: conexion.close()

"""

# ================= EJEMPLOS =================
# 1. IMPORTAR EL MÓDULO
import sqlite3  # Importa el módulo para trabajar con SQLite

# 2. CREAR LA CONEXIÓN Y EL CURSOR
conexion = sqlite3.connect("mi_estudio.db")  # Crea o abre la base de datos
cursor = conexion.cursor()  # Crea un cursor para ejecutar consultas

# 3. EJECUTAR COMANDOS

# Crear la tabla si no existe
cursor.execute("""
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- ID automático
    nombre TEXT NOT NULL,                  -- Nombre del estudiante
    curso TEXT                             -- Curso del estudiante
)
""")
conexion.commit()  # Guarda los cambios

# Insertar un registro
cursor.execute(
    "INSERT INTO estudiantes (nombre, curso) VALUES (?, ?)",
    ("Ana Gómez", "Flask Back-End")
)  # Agrega un estudiante
conexion.commit()  # Guarda el registro

# Consultar todos los registros
cursor.execute("SELECT * FROM estudiantes")  # Obtiene todos los estudiantes
estudiantes = cursor.fetchall()  # Guarda los resultados en una lista

print("--- LISTA DE ESTUDIANTES EN LA BD ---")  # Título

# Recorre e imprime cada estudiante
for e in estudiantes:
    print(f"Estudiante #{e[0]}: {e[1]} - Curso: {e[2]}")

# 4. CERRAR LA CONEXIÓN
cursor.close()  # Cierra el cursor
conexion.close()  # Cierra la conexión con la base de datos

print("\n[Base de datos cerrada y protegida con éxito]")  # Mensaje final
