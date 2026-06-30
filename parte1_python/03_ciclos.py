"""
================= Punto 3. Ciclos — for y while =================
Los ciclos permiten repetir instrucciones. Investigue la diferencia entre for (iteración sobre colecciones) y while (repetición con condición), y cómo usar break y continue.
¿Por qué investigarlo? Automatizar tareas repetitivas es una de las ventajas del software. Recorrer listas, procesar registros, mostrar menús.


---- Investigación (que es y por qué es importante) ----
Los ciclos permiten ejecutar un mismo bloque de código varias veces sin necesidad de escribirlo repetidamente, siendo los ciclos más utilizados el for y el while. Estos son importantes porque permiten automatizar tareas repetitivas como recorrer listas de datos, realizar cálculos, procesar información y ejecutar instrucciones varias veces sin escribir el mismo código repetidamente. Además, las instrucciones break y continue ofrecen un mayor control sobre la ejecución de los ciclos, permitiendo detenerlos o saltar determinadas iteraciones según sea necesario.

# CICLO FOR: El ciclo for se utiliza para recorrer o iterar sobre una colección de datos, como listas, tuplas, cadenas de texto o rangos de números. Es importante poque se sabe casi de antemano cuántas veces se ejecutará, siendo casi imposible generar un "ciclo infinito" por error. EJ-SINTAXIS:
for variable in colección:
    # Código a ejecutar

# CICLO WHILE: El ciclo while repite un bloque de código mientras una condición sea verdadera (True), entonces cuando la condición deja de cumplirse, el ciclo termina.  Es importante porque se necesita cuando el número de repeticiones depende de factores externos que no se controlan en el código. EJ-SINTAXIS:
while condición:
    # Código a ejecutar

# INSTRUCCIÓN BREAK: La instrucción break se escribe dentro de un ciclo (for o while), generalmente acompañada de una condición (if). Cuando se ejecuta se interrumpe inmediatamente un ciclo (aunque todavía queden repeticiones por realizar) y salta a la primera línea de código que esté fuera de este.

# INSTRUCCIÓN CONTINUE: La instrucción continue también se coloca dentro de un ciclo y normalmente se utiliza junto con una condición (if). Cuando se ejecuta no destruye el ciclo como pasa con break, sino que omite la iteración actual y continúa con la siguiente repetición del ciclo es decir que en ese preciso instante, ignora el código que quede abajo y salta inmediatamente al inicio del ciclo para evaluar el siguiente elemento o condición.

"""

# ================= EJEMPLOS =================

# ---- Sintaxis de for ----
for numero in range(1, 6): # El ciclo recorre los números del 1 al 5 utilizando range()
    print(numero)

# ---- Sintaxis de while ----
contador=0
while contador <= 5:
    print(contador)
    contador += 1 # El ciclo continúa ejecutándose hasta que contador sea mayor que 5
    
# ---- Instruccion break ----  
for numero in range(1, 11):
    if numero == 6:
        break # Cuando numero vale 6, el ciclo se detiene
    print(numero)

# ---- Instruccion continue ----    
for numero in range(1, 6):
    if numero == 3: # Cuando el número es 3, no se imprime y el ciclo continúa con el siguiente valor
        continue
    print(numero)