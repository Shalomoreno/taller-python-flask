"""
================= Punto 8.  Programacion Orientada a Objetos — Clases y Objetos =================
POO organiza el código en clases que representan entidades del mundo real. Investigue cómo definir una clase con class, el método __init__, atributos de instancia y métodos.
¿Por qué investigarlo? Flask y muchas librerías de Python usan POO. Entender clases permite crear modelos de datos para sus aplicaciones web.

---- Investigación (que es y por qué es importante) ----
La Programación Orientada a Objetos (POO) es un paradigma que permite diseñar el software estructurando el código en torno a "objetos" en lugar de solo funciones y variables sueltas. Es importante porque permite desarrollar sistemas más modulares, reutilizables y fáciles de mantener, adaptándose de forma intuitiva a la resolución de problemas.

# COMO DEFINIR UNA CLASE
Para definir una clase se utiliza la palabra clave class, una clase es un molde, plantilla o tipo de dato personalizado que define las propiedades y comportamientos que tendrán los objetos creados a partir de ella. Es importante porque organiza el codigo y permite la reutilizacion de este.

# METODO __init__
Es el constructor de la clase. Se ejecuta de forma automática e inmediata cada vez que creamos un nuevo objeto (instancia) a partir de la clase. Es importante porque garantiza que ningún objeto nazca "incompleto" o roto

# ATRIBUTOS DE INSTANCIA
Los atributos de instancia son variables que pertenecen exclusivamente a un objeto específico creado a partir de la clase. Se definen dentro del método __init__ utilizando la sintaxis self.nombre_atributo = valor. Gracias a self, cada objeto mantiene sus propios datos aislados de los demás objetos de la misma clase. Es importante porque le da individualidad a los objetos

# METODOS
Los métodos son funciones definidas dentro del cuerpo de una clase. La única diferencia con una función normal es que su primer parámetro debe ser obligatoriamente self, otorgandole la capacidad de acceder, leer y modificar los atributos del objeto que los mandó a llamar.

"""

# ================= EJEMPLOS =================

# ---- COMO DEFINIR UNA CLASE ----
class Usuario:
    pass  # Indica un bloque vacío temporalmente

# ---- METODO __init__ ----
class Usuario:
    def __init__(self, nombre_usuario):
        # Configuración inicial
        print(f"Creando al usuario {nombre_usuario}")

# ---- ATRIBUTOS DE INSTANCIA ----
class Usuario:
    def __init__(self, email, rol):
        self.email = email  # Atributo de instancia
        self.rol = rol      # Atributo de instancia

# ---- METODOS ----
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):  # Esto es un método
        return f"Hola, mi nombre de usuario es {self.nombre}"
