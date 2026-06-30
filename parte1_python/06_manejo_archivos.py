"""
================= Punto 6.  Manejo de Archivos — open, read, write =================
Python puede leer y escribir archivos de texto y otros formatos. Investigue cómo usar open() con los modos "r", "w", "a", el uso de with, y cómo leer línea por línea.
¿Por qué investigarlo? Las aplicaciones necesitan guardar datos en archivos: registros, configuraciones, logs. Es la base antes de usar bases de datos

---- Investigación (que es y por qué es importante) ----
El manejo de archivos en Python es el proceso de crear, abrir, leer, escribir y modificar archivos dentro de un código, para que los programas almacenen y recuperen datos de forma persistente utilizando por ejemplo archivos de texto (como .txt) o archivos binarios (imágenes, música). Es importante porque aporta persistencia a los programas, permitiendo que la información se guarde de forma permanente en el disco duro, ya que, sin esta capacidad, todos los datos o resultados generados se pierden al cerrar el programa, ya que la memoria RAM es temporal.

# LA FUNCIÓN OPEN() Y SUS MODOS ("r", "w", "a")
La función integrada open() sirve para conectar el script de Python con un archivo en el sistema operativo. Recibe principalmente dos argumentos: la ruta del archivo y el modo de apertura, que define qué tienes permitido hacer con él. Es importante porque se utiliza para abrir un archivo y poder trabajar con él. EJ-SINTAXISzz
archivo = open("archivo.txt", "modo")

| Modo  | Descripción                                                                                    | ¿Cómo se usa?                                                                                     |
| ----- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `"r"` | Abre un archivo para lectura. El archivo debe existir.                                         | Se utiliza cuando solo se desea consultar o leer el contenido de un archivo.                      |
| `"w"` | Abre un archivo para escritura. Si no existe lo crea y si existe, borra su contenido anterior. | Se utiliza cuando se quiere crear un archivo nuevo o reemplazar completamente su contenido.       |
| `"a"` | Abre un archivo para agregar información al final sin borrar el contenido existente.           | Se utiliza cuando se desea añadir nueva información conservando todo lo que ya estaba almacenado. |


# USO DE WITH
La instrucción with permite abrir un archivo de forma segura, ya que cuando se abre un archivo con archivo = open(), se esta obligado a cerrarlo usando archivo.close(), entnces with garantiza que este se cierre automáticamente en el momento en que el bloque de código termine de ejecutarse, incluso si ocurre un error o una excepción a mitad de camino. Es importante porque dejar archivos abiertos en el sistema es peligroso y puede generar fallas o errores.

# COMO LEER LINEA POR LINEA
Redulta que cuando se trabaja con archivos de texto grandes, cargarlos por completo en la memoria RAM usando métodos como .read() es ineficiente. Para solucionarlo, en Python, el objeto de archivo devuelto por open() se puede iterar, lo que significa que se puede usar un ciclo for para recorrer el archivo directamente, de esta manera procesando una línea a la vez de forma secuencial. Es importante porque mejora el rendimiento y la escalabilidad, debido que al leer línea por línea, la memoria utilizada por Python siempre se mantiene baja, sin importar si el archivo que tan amplio sea el archivo.

"""

# ================= EJEMPLOS =================

# ---- LA FUNCIÓN OPEN() Y SUS MODOS ("r", "w", "a") ----
# Modo w: escribe texto y crea el archivo si no existe
ruta_archivo = "ejemplo_archivo.txt"
with open(ruta_archivo, "w") as archivo: 
    archivo.write("Hola mundo\n")  # escribe una línea
# Aquí el archivo ya se cerró de forma automática e invisible por el with

# Modo r: lee todo el archivo
with open(ruta_archivo, "r") as archivo:
    contenido = archivo.read()
print(contenido)  # muestra el texto guardado

# Modo a: agrega una línea al final
with open(ruta_archivo, "a") as archivo:
    archivo.write("Segunda línea\n")

# Leer línea por línea
with open(ruta_archivo, "r") as archivo:
    for linea in archivo:
        print(linea.strip())  # imprime cada línea sin salto extra

