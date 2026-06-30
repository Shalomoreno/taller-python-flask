"""
================= Punto 7. Manejo de Excepciones — try, except, finally =================
Los errores en tiempo de ejecución pueden detener el programa. Investigue cómo usar try/except para capturar errores, except con tipos específicos de excepción, y finally.
¿Por qué investigarlo? Una aplicación web profesional nunca debe "caerse" por un error inesperado. El manejo de excepciones hace los programas robustos.

---- Investigación (que es y por qué es importante) ----
En Python, los errores y excepciones se gestionan utilizando los bloques try, except, else y finally. Esto permite que el programa capture errores inesperados, los controle de manera segura y continúe ejecutándose en lugar de cerrarse. Es importante porque garantiza un software robusto y confiable al separar la lógica del programa de la gestión de fallos.

# COMO USAR TRY/EXCEPT
Para usar la instrucción try, primero se define un bloque de código en el que se sospecha que podría ocurrir un error en tiempo de ejecución y luego justo debajo, la instrucción except que define el bloque de código de "rescate" que se ejecutará inmediatamente si algo falla dentro del try. Si todo corre a la perfección, el bloque except es ignorado por Python. Es importante porque evita un colapso en el código.

# EXCEPT CON TIPOS ESPECIFICOS DE EXCEPCION
Resulta que un bloque except genérico atrapa cualquier error, lo cual no es una buena práctica porque oculta fallos ocultos del código, entonces Python permite encadenar múltiples bloques except, cada uno diseñado para capturar un tipo específico de error (como ZeroDivisionError, ValueError, TypeError o FileNotFoundError). Es importante porque permite dar respuestas precisas

| Excepción           | ¿Cuándo ocurre?                                                      |
| ------------------- | -------------------------------------------------------------------- |
| `ZeroDivisionError` | Cuando se intenta dividir un número entre cero.                      |
| `ValueError`        | Cuando un valor tiene un formato o tipo inválido para una operación. |
| `TypeError`         | Cuando se realiza una operación entre tipos de datos incompatibles.  |
| `FileNotFoundError` | Cuando se intenta abrir un archivo que no existe.                    |

# FINALLY
El bloque finally es una sección opcional que se coloca al final de la estructura de excepciones, este siempre se va a ejecutar, sin importar si el código dentro del try funcionó perfectamente o si ocurrió un error que fue (o no fue) atrapado por algún except. Es importante para la liberación obligatoria de recursos

"""

# ================= EJEMPLOS =================

# ---- COMO USAR TRY/EXCEPT ----
try:
    numero = int(input("Introduce un número: ")) # 
except:
    print("¡Eso no es un número válido!") 

# ---- EXCEPT CON TIPOS ESPECIFICOS DE EXCEPCION ----
try:
    resultado = 10 / int(input("Divide 10 entre: "))
except ValueError:
    print("Error: Debes ingresar un número entero.") # Manejo del error específico
except ZeroDivisionError:
    print("Error: No puedes dividir un número entre cero.")

# ---- FINALLY ----
try:
    archivo = open("datos.txt", "r")
    # Procesar archivo...
except FileNotFoundError:
    print("El archivo no existe.") # Manejo del error
finally:
    print("Cerrando recursos...")
    # Este bloque corre pase lo que pase