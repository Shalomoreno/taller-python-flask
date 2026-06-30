"""
================= Punto 5. Listas, Tuplas y Diccionarios =================
Python tiene estructuras de datos fundamentales: listas (mutables), tuplas (inmutables) y diccionarios (clave-valor). Investigue cómo crear, acceder, modificar y recorrer cada una.
¿Por qué investigarlo? Son las estructuras con las que se almacena y organiza la información en la mayoría de aplicaciones web.


---- Investigación (que es y por qué es importante) ----
Las estructuras de datos en Python son los contenedores que nos permiten organizar, almacenar y manipular información de manera eficiente. Son importnates porque permiten agrupae datos relacionados, la optimización de los recurso como buscar valores rápidamente sin importar la posición.

# LISTAS(MUTABLES): Una lista es una estructura de datos que se utiliza para almacenar múltiples elementos en una sola variable, estas se definen utilizando corchetes [] y separando los elementos con comas, además pueden contener diferentes tipos de datos, tambien son mutables lo que quiere decir que se pueden cambiar sus elementos despues de haberlos creado. Es importante porque dan la flexibilidad de actualizar la información sobre la marcha.

# - Acceder: Se accede a sus elementos mediante su índice numérico (empezando desde el 0) usando la sintaxis lista[indice].
# - Modificar: Debido a que las lsitas son mutables, se pueden cambiar sus elementos directamente (lista[0] = nuevo_valor), tambien agregar elementos con .append() o eliminarlos con .remove().
# - Recorrer: Se recorren fácilmente con un ciclo for elemento in lista:

# TUPLAS(INMUTABLES): Así como una lista, las tuplas son secuencias ordenadas de elementos, pero estas son inmutables. Se definen utilizando paréntesis () y separando los valores por comas. Son importantes porque aseguran que una colección de datos no se pueda modificar, aportando seguridad y velocidad

# - Acceder: Al igual que las listas, se accede a ellas mediante índices de los valores (tupla[0]).
# - Modificar: Las tuplas no se pueden modificar, ya que si se intenta reasignar un elemento, añadirlo o borrarlo una vez creada la tupla, el lenguaje de Python lanzará un TypeError.
# - Recorrer: Se recorren exactamente igual que las listas usando un ciclo for.

# DICCIONARIOS: Los diccionarios son colecciones de elementos, Se definen usando llaves {} y es donde guardan la información en parejas de clave (key) y valor (value). No se accede a ellos por números de posición, sino por el nombre de su clave. Son importantes porque permiten estructurar datos complejos de una forma humana y lógica

# - Acceder: Se accede al valor usando la clave entre corchetes: diccionario["clave"]
# - Modificar: Son mutables, lo que quiere decir que se puede actualizar un valor existente asignándole uno nuevo a su clave, o crear un par clave-valor nuevo simplemente escribiendo una clave que no existía.
# - Recorrer: Se pueden recorrer sus claves, sus valores o ambos al mismo tiempo usando el método .items().

"""

# ================= EJEMPLOS =================

# ---- LISTAS (MUTABLES) ----
# 1. Crear una lista de tareas
tareas = ["Estudiar Python", "Ir al gimnasio", "Comprar café"]

# 2. Acceder al primer elemento (índice 0)
primera_tarea = tareas[0] # Se asigna a las variable un valor de la lista
print(f"Primera tarea: {primera_tarea}")

# 3. Modificar la lista (Cambiar el café por té y agregar una nueva tarea)
tareas[2] = "Comprar té"
tareas.append("Lavar la ropa")
print(f"Lista modificada: {tareas}")

# 4. Recorrer la lista con un ciclo
print("--- Mis tareas del día ---")
for tarea in tareas:
    print(f"- {tarea}") # Se utiliza el ciclo for
    
    
# ---- TUPLAS (INMUTABLES) ----
# 1. Crear una tupla con las coordenadas
coordenadas = (4.6097, -74.0817)

# 2. Acceder a la latitud y longitud
y = coordenadas[0]
x = coordenadas[1] # Se asignan a las variables un valor de la tupla
print(f"Latitud: {y}, Longitud: {x}")

# 3. Intentar modificar
# coordenadas[0] = 5.1234  # -> TypeError: 'tuple' object does not support item assignment

# 4. Recorrer la tupla
print("--- Leyendo coordenadas ---")
for componente in coordenadas:
    print(f"Valor numérico: {componente}") # Se utiliza el ciclo for
    

# ---- DICCIONARIOS ----
# 1. Crear un diccionario
smartphone = {
    "marca": "Apple",
    "modelo": "iPhone 15",
    "almacenamiento_gb": 128
}

# 2. Acceder a un valor mediante su clave
print(f"Modelo del teléfono: {smartphone['modelo']}")

# 3. Modificar un valor y añadir una clave nueva
smartphone["almacenamiento_gb"] = 256  # Modifica un valor existente
smartphone["color"] = "Negro Titanio"  # Agrega una nueva propiedad clave-valor
print(f"Diccionario actualizado: {smartphone}")

# 4. Recorrer el diccionario (Clave y Valor al mismo tiempo)
print("--- Especificaciones Técnicas ---")
for clave, valor in smartphone.items():  # método .items() para recorrer
    print(f"{clave.capitalize()}: {valor}")