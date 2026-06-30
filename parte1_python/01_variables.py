"""
================= Punto 1. Variables y Tipos de Datos =================
Python maneja diferentes tipos de datos: enteros (int), decimales (float), cadenas de texto (str) y booleanos (bool). Investigue cómo se declaran variables, cómo funciona el tipado dinámico y cuáles son los tipos de datos más comunes.
¿Por qué investigarlo? Es la base de cualquier programa. Sin entender los tipos de datos no puede manipular información correctamente.


---- Investigación (que es y por qué es importante) ----
En python, las variables son "etiquetas" o "nombres" las cuales permiten hacer referencia a los datos, en otros terminos las variables se en guardan en unas cajas llamadas objetos. Y son importantes porque almacenan información, esta informacion puede ser de diferentes tipos de datos y depende de lo que se quiera guardar.

Se declaran con el simbolo "=", de tal modo que si por ejemplo se escribe la instrucción "a=2" se crea el objeto "2", este objeto tendrá un identificador unico, que en este caso es la variable "a", además hay que tener en cuenta que las variables no pueden tener espacios ni tampoco se pueden repetir.

Además el lenguaje de pythom utiliza tipado dinámico en el cual, el intérprete(Python) identifica automáticamente el tipo de dato según el valor que se le asigne, lo que quiere decir que en una misma variable se puede cambiar de tipo durante la ejecución de un programa. Esto es importante porque sirve para que Python sepa qué clase de información está manejando, ya que por ejemplo no es lo mismo guardar un número para hacer operaciones matemáticas que guardar un texto para mostrar un mensaje, ademas esto hace que escribir programas sea más rápido y flexible.

Los tipos de datos más comunes son:

int (entero): almacena números enteros, sin decimales.
Ejemplo: 5, -20, 100
float (decimal): almacena números con decimales.
Ejemplo: 3.14, 8.5, -2.75
str (cadena de texto): almacena texto entre comillas simples o dobles.
Ejemplo: "Hola", "Python"
bool (booleano): almacena únicamente dos valores: True (verdadero) o False (falso).

"""

# ================= EJEMPLOS =================

# ---- Variable ----
a = 2 #Donde "a" es la variable y "2" es su valor, se observa que con "=" se puede declarar

# ---- Tipos de Datos ----
ciudad = "Cartagena" #Variable tipo str
temperatura = 20 #Variable tipo int
precio = 1669556.55 #Variable tipo float
llueve = False #Variable
print("El tipo de datos de las variables son: \n En ciudad es: ", type(ciudad), " En temperatura es: ", type(temperatura), " En precio es: ", type(precio), " Y en llueve es: ", type(llueve))

# A parte de esos tipo de datos que son los más comunes tambien están:
frutas = ["manzana", "pera", "uva"] #Listas - Variable tipo list
coordenadas = (10, 20) #Tuplas - Variable tipo tuple
persona = {
    "nombre": "Ana",
    "edad": 22
} #Diccionarios - Variable tipo dict


#---- Tipado Dinámico ----
dato = 10        # Es un entero (int)
print(type(dato))
dato = "Hola"    # Ahora es una cadena (str)
print(type(dato))
dato = 3.14      # Ahora es un decimal (float)
print(type(dato))
