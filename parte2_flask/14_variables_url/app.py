"""
================= Punto 14. Variables de URL y parametros de consulta =================
Flask permite capturar datos directamente desde la URL. Investigue variables de ruta (), tipos de conversor (int, float, string), y parametros de consulta con request.args.
¿Por qué investigarlo? Las APIs REST usan variables de URL para identificar recursos: /usuarios/5, /productos/laptop. Son esenciales en el desarrollo moderno.

---- Investigación (que es y por qué es importante) ----

# VARIABLES DE RUTA () Y TIPOS DE CONVERSOR (int, float, string)
Las variables de ruta se definen dentro del decorador @app.route usando la sintaxis <nombre_variable> y son los que permiten capturar información directamente desde la URL y utilizarla dentro de una función en Flask.
En cambio los conversores indican el tipo de dato que Flask debe recibir en una variable de la ruta, además este permite que el dato de la URL se transforme automáticamente a un tipo de dato específico de Python antes ser usado en una función. Esto es importante porque asegura que los datos recibidos tengan el tipo correcto antes de ser utilizados.

| Conversor | Descripción                             | Ejemplo           |
| --------- | --------------------------------------- | ----------------- |
| `string`  | Recibe texto (es el valor por defecto). | `<string:nombre>` |
| `int`     | Recibe números enteros.                 | `<int:id>`        |
| `float`   | Recibe números decimales.               | `<float:precio>`  |

# PARAMETROS DE CONSULTA CON request.args
Por otra parte, request.args permite obtener información enviada como parámetros de consulta en la URL. Estas herramientas hacen que las aplicaciones sean más dinámicas y puedan responder de forma diferente según los datos que reciba el usuario. Es importante porque permite recibir información enviada en la URL para realizar búsquedas, filtros o consultas.

"""

# ================= EJEMPLOS =================

from flask import Flask, request, render_template # Importa Flask y 'request' para capturar parámetros de consulta
app = Flask(__name__)

@app.route("/usuario/<int:id_usuario>")  # '<int:>' obliga a que la variable de la ruta sea un número entero
def ver_usuario(id_usuario):  # Pasa el valor de la URL directamente como un argumento 'int'
    return f"Usuario ID: {id_usuario} (tipo: {type(id_usuario).__name__})"

@app.route("/producto/<nombre>")  # Al omitir el convertidor, Flask lo recibe por defecto como string
def ver_producto(nombre):
    return f"Producto: {nombre}"

@app.route("/precio/<float:valor>")  # '<float:>' valida y convierte el parámetro de la ruta a número decimal
def ver_precio(valor):
    return f"Precio recibido: {valor}"

@app.route("/buscar")  # Ruta estándar para manejar parámetros tradicionales de consulta (?clave=valor)
def buscar():
    termino = request.args.get("q", "")  # 'request.args.get' busca el valor de '?q=' en la URL de forma segura
    return f"Buscando: '{termino}'" if termino else "Use /buscar?q=texto"

@app.route("/")
def inicio():
    return render_template("formulario.html")

if __name__ == "__main__":
    app.run(debug=True)  # Arranca el servidor local con el modo depurador y autorecarga activos