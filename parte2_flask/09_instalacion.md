# ================= Punto 9.  Que es Flask y como instalarlo =================
Flask es un microframework web de Python que permite crear aplicaciones web de forma sencilla. Investigue qué es un framework, qué es un microframework, la diferencia con Django y cómo instalar Flask con pip.
¿Por qué investigarlo? Flask es la puerta de entrada al desarrollo web con Python. Ligero, flexible y muy usado en startups y proyectos profesionales.

# ---- Investigación (que es y por qué es importante) ----

# QUE ES UN FRAMEWORK
Un framework (o marco de trabajo) es un conjunto de herramientas, librerías, módulos y reglas de diseño preestablecidas que sirven como base para desarrollar aplicaciones de software. La característica clave de un framework es la inversión de control: no se controla el flujo del programa principal, sino que el framework dicta la estructura y se "rellenan" los espacios en blanco con lógica propia. Es importante porque uno solo se concentra en lo que hace la aplicación 

# QUE ES UN MICROFRAMEWORK
Un microframework es un framework web minimalista, esto no significa que sea para proyectos "pequeños", sino que tiene un núcleo sumamente ligero y no viene con soluciones predeterminadas para tareas avanzadas, ya que por ejemplo, no incluye de fábrica un sistema para conectarse a bases de datos (ORM), un panel de administración, ni validadores de formularios, sino que ofrece solo lo mínimo para recibir peticiones web y enviar respuestas, permitiendo que el desarrollador añada librerías externas según lo necesite. Es importante poruue da libertad absoluta y evita el "bloatware" (software inflado e innecesario), ya que no te obliga a usar herramientas que no quieres. 

# DIFERENCIA CON Django
Mientras que Flask adopta la flexibilidad y el minimalismo (microframework), en cambio Django adopta "batteries-included" (baterías incluidas), es decir que  Django al ser un framework robusto, pesado y "opinado", te exige programar a su manera, ya que esta diseñado para acelerar el desarrollo de aplicaciones web gigantescas.

| Característica | Flask                         | Django                               |
| -------------- | ----------------------------- | ------------------------------------ |
| Tipo           | Microframework                | Framework completo                   |
| Tamaño         | Ligero                        | Más robusto                          |
| Flexibilidad   | Alta                          | Menor, sigue una estructura definida |
| Ideal para     | Proyectos pequeños y medianos | Proyectos grandes y complejos        |


# COMO INSTALLAR FLASK CON PIP
Flask es un microframework de Python que permite crear aplicaciones web de manera sencilla, rápida y flexible, ya que proporciona las herramientas esenciales para desarrollar sitios y aplicaciones web sin imponer una estructura compleja. Es importante porque facilita el aprendizaje del desarrollo web con Python y es ampliamente utilizado para crear APIs, aplicaciones web y proyectos profesionales.

1. Abre tu terminal (o consola de comandos)

2. Crear una carpeta para tu proyecto y entrar en ella:
    mkdir mi_app_web
    cd mi_app_web

3. Crear y activar un entorno virtual (el "escudo protector" de tu proyecto):
    - En windows:
        python -m venv venv
        venv\Scripts\activate
    - En macOS / Linux:
        python3 -m venv venv
        source venv/bin/activate
    (Sabrás que funcionó porque verás un (venv) al inicio de tu línea de comandos).

4. Instalar Flask usando pip:
    pip install Flask
