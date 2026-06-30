"""
================= Punto 4. Funciones — def, parámetros, return =================
Las funciones permiten organizar el código en bloques reutilizables. Investigue cómo definir funciones con def, enviar parámetros, valores por defecto y retornar resultados con return
¿Por qué investigarlo? Evita repetir código. Una función bien escrita se usa muchas veces y hace el programa más organizado y fácil de mantener.

---- Investigación (que es y por qué es importante) ----
Las funciones son bloques de código reutilizables que realizan una tarea específica. Estas pueden recibir información mediante parámetros (las variables que se definen dentro de una función para recibir los datos que se le envían cuando se llama), utilizar valores por defecto y devolver un resultado. Son importantes porque las funciones evitan repetir el mismo codigo una
y otra vez, haciendo a un programa mas organizado, mas corto y mucho mas sencillo. EJ-SINTAXIS
def nombre_funcion(parámetros):
    # Código de la función
    return resultado

# COMO SE DEFINEN: Para crear una función en Python se utiliza la palabra clave reservada def, seguida del nombre de la función, paréntesis () y dos puntos ":". Además hay que ener en cuenta que todo el bloque de código que pertenece a la función debe ir correctamente indentado. Es importante porque permiten que una misma función trabaje con diferentes datos sin tener que modificar su código.

# COMO SE ENVIAN PARAMETROS: Los parámetros son variables que se declaran entre los paréntesis de la función al definirla,siendo datos que recibe una función para trabajar con ellos y actúando como contenedores para recibir datos del exterior cuando la función es invocada. Son importantes porque hace que las funciones sean dinámicas y reutilizables.

# VALORES POR DEFECTO: Los valores por defecto permiten asignar un valor automáticamente a un parámetro si el usuario no envía uno, permitiendo  flexibilidad y comodidad. Es importante porque evitan errores y permiten llamar a una función sin proporcionar todos los argumentos.

# RETORNAR RESULTADOS CON RETURN: La instrucción return se utiliza para que una función finalice su ejecución y devuelva un valor o resultado al bloque de código que la llamó, además, si una función no tiene un return explícito, entonces por defecto devolverá el valor None de forma invisible. Es importante porque permite obtener y reutilizar el resultado de una función en otras partes del programa.

"""

# ================= EJEMPLOS =================

# ---- Como se definen ----
def saludar(): # Se define la función saludar
    print("Hola, bienvenido.")
saludar() # Para ejecutar la función, se llama por su nombre en este caso "saludar"

# ---- Como se envian parámetros ----
def saludar(nombre):
    print("Hola", nombre)
saludar("Juan") # En este caso, nombre es el parámetro y "Juan" es el argumento que se envía a la función
    
# ---- Valores por defecto ----  
def saludar(nombre="Invitado"):
    print("Hola", nombre)
saludar() # Hola Invitado
saludar("María") # Hola María

# ---- Retornas resultado con return ----    
def sumar(a, b):
    return a + b
resultado = sumar(5, 8)
print(resultado) # En este caso, la función devuelve la suma de los dos números.