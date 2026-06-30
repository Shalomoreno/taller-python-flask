"""
================= Punto 2. Estructuras de Control — if, elif, else =================
Las estructuras condicionales permiten que el programa tome decisiones. Investigue la sintaxis de if, elif y else en Python, la indentación obligatoria y cómo se comparan valores.
¿Por qué investigarlo? Todo programa real necesita tomar decisiones: si el usuario está autenticado, si el stock es suficiente, si la nota es aprobatoria.


---- Investigación (que es y por qué es importante) ----
En python, las estructuras condicionales son aquellas que le permiten a un programa tomar decisiones a partir de una condición lógica ya sea verdadera o falsa, ejecutando distintos bloques de código según el resultado de la condición. Estas son importantes porque permite que un aplicativo tenga distintos caminos segun el resultado de una condición, es decir que, permiten la toma de decisiones, la interactividad y la validación de datos.

Las estructuras de control utilizan las palabras reservadas if, elif y else. Se dividen principalmente en tres tipos que son simples (Si / If), Dobles (Si-No / if-else) y Múltiples (Según sea / else if)


# SINTAXIS DE IF: La instrucción if (si) ejecuta un bloque de código únicamente cuando la condición es verdadera (True)

# SINTAXIS DE ELIF:  La instrucción elif (que la abreviatura de else if) permite comprobar una nueva condición cuando la condición del if es falsa, además se pueden utilizar varios elif dentro de una misma estructura.

# SINTAXIS DE ELSE: La instrucción else se ejecuta cuando ninguna de las condiciones anteriores se cumple (False)

Hay que tener en cuanta que se puede tener tantos elif como se necesite en la estructura, pero solo se puede tener un if al principio y un else (que es opcional) al final. Además en Python, la indentación, (es decir los espacios en blanco al inicio de una línea de código) no se usa solo para que el código se vea limpio, sino que esta es un requisito obligatorio dentro de la sintaxis, siendo muy importante ya que es la forma en que el lenguaje sabe qué líneas de código pertenecen a un bloque específico por ejemplo en este caso qué se debe ejecutar dentro de un if.

Así mismo, estos valores se comparan a partir de los operadores racionales: 
| Operador | Significado       | Ejemplo  |
| -------- | ----------------- | -------- |
| "=="     | Igual que         | "x == 5" |
| "!="     | Diferente de      | "x != 5" |
| ">"      | Mayor que         | "x > 5"  |
| "<"      | Menor que         | "x < 5"  |
| ">="     | Mayor o igual que | "x >= 5" |
| "<="     | Menor o igual que | "x <= 5" |

Y si se quiere evaluar una condició simultáneamente se utilizan los operadores lógicos (not, and, or)
| Operador | Significado                                        | Ejemplo            |
| -------- | -------------------------------------------------- | ------------------ |
| "and"    | Verdadero si ambas condiciones son verdaderas      | "x > 5 and y < 10" |
| "or"     | Verdadero si al menos una condición es verdadera   | "x > 5 or y < 10"  |
| "not"    | Niega o invierte el valor de una condición         | "not x > 5"`       |

"""

# ================= EJEMPLOS =================

condicion_1 = 5 < 3
condicion_2 = 3 > 4

if condicion_1: # Se ejecuta si la condicion_1 es verdadera
    print("Se cumple la condición 1")
elif condicion_2: # Se ejecuta si la condicion_1 fue falsa, pero la condicion_2 es verdadera
    print("Se cumple la condición 2")
else: # Se ejecuta si ninguna de las condiciones anteriores fue verdadera
    print("No se cumplió ninguna condición")

# ---- Sintaxis de if ----
edad = 18 
if edad >= 18: # Si la variable "edad" es mayor o igual a 18, entonces imprime ->
    print("Eres mayor de edad.")


# ---- Sintaxis de elif ----
nota = 3.8

if nota >= 4.5: # Si la nota es mayor o igual a 4.5 entonces ->
    print("Excelente")
elif nota >= 3.0: # Si la nota es mayor o igual a 3.0 entonces ->
    print("Aprobaste")
elif nota >= 2.0: # Si la nota es mayor o igual a 2.0 entonces ->
    print("Debes mejorar")
    
# ---- Sintaxis de elif ----
nota = 1.8

if nota >= 3.0: # Si la nota es mayor o igual a 3.0 entonces ->
    print("Aprobaste")
else: # De lo contrario / Si ninguna condición se cumple entonces ->
    print("Reprobaste")


# ---- Indentación ----

# CORRECTA:
edad = 20
if edad >= 18:
    print("Puedes ingresar.")

# INCORRECTA: 
# edad = 20
# if edad >= 18:
# print("Puedes ingresar.") FALTA LA IDENTACION para que la condicion identifique que bloque de codigo debe de ejecutar



# ---- Cperadores ----
edad = 20
tiene_documento = True

if edad >= 18 and tiene_documento: # La condicion contiene el operdador ">=" (Mayor o igual) y el "and" cuando ambas condiciones son verdaderas
    print("Puede ingresar.")