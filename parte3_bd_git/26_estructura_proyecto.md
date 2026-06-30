# ================= Punto 26. Estructura profesional de un proyecto Flask =================
Un proyecto Flask profesional tiene una estructura de carpetas definida. Investigue como organizar: app.py, templates/, static/, requirements.txt, .gitignore, y README.md con la descripcion del proyecto.
¿Por qué investigarlo? La estructura correcta hace el proyecto mantenible y entendible por cualquier desarrollador. Es lo primero que evalua un revisor de codigo.

# ---- Investigación (que es y por qué es importante) ----
Una estructura profesional en Flask consiste en organizar los archivos y carpetas del proyecto de forma ordenada para que el código sea fácil de entender, mantener y ampliar. En lugar de colocar todos los archivos en una sola carpeta, cada elemento tiene una función específica, lo que facilita el trabajo tanto individual como en equipo. Es importante porque un proyecto bien organizado permite encontrar los archivos rápidamente, facilita el mantenimiento del código y hace que otros desarrolladores puedan comprender el proyecto con mayor facilidad. Además, una buena estructura es uno de los primeros aspectos que revisan los profesores, revisores de código y empresas al evaluar un proyecto.

# COMO ORGANIZAR UN PROYECTO FLASK
1. app.py -> Es el archivo principal de la aplicación. Contiene la creación de la aplicación Flask, las rutas, la conexión con la base de datos y la lógica principal del proyecto. Es impotante porque es el punto de inicio de la aplicación y coordina el funcionamiento de todo el proyecto.

2. templates/ -> Es la carpeta donde se guardan los archivos HTML que Flask mostrará al usuario mediante el motor de plantillas Jinja2. Es importante porque permite separar el diseño de la lógica del programa, haciendo que el código sea más limpio y fácil de mantener.
EJ:
templates/
├── base.html
└── index.html

3. static/ -> En esta carpeta se almacenan los archivos estáticos del proyecto, como hojas de estilo (CSS), imágenes y archivos JavaScript. Es impostante porque organiza todos los recursos visuales del sitio web y evita mezclarlos con el código de Python.
EJ:
static/
├── style.css
├── logo.png
└── script.js

4. requirements.txt -> Es un archivo que contiene la lista de todas las librerías necesarias para ejecutar el proyecto, junto con sus versiones. Es importante porque permite que cualquier persona pueda instalar las mismas librerías del proyecto y ejecutarlo correctamente en otro computador.
Se puede generar con:
pip freeze > requirements.txt
Para instalar las dependencias:
pip install -r requirements.txt

5. .gitignore -> Es un archivo que indica cuáles archivos o carpetas Git no debe subir al repositorio. Es importante porque evita subir archivos temporales, entornos virtuales, información privada o archivos que pueden generarse nuevamente.
EJ:
venv/
__pycache__/
*.pyc
.env

6. README.md -> Es el documento principal del proyecto. En él se explica qué hace la aplicación, cómo instalarla, cómo ejecutarla y qué tecnologías utiliza. Es importante porque es la primera información que leen otras personas al entrar al repositorio. Un buen README facilita comprender y utilizar el proyecto
Generalmente incluye: Nombre del proyecto, Descripción, Requisitos, Instalación, Ejecución y Autor.

# Ejemplo funcional (estructura real usada en este repositorio)

taller-python-flask/
├── README.md              <- documentacion principal del repositorio
├── INVESTIGACION.md       <- investigacion de los 28 puntos
├── .gitignore              <- archivos que Git debe ignorar
├── requirements.txt        <- dependencias del proyecto
├── parte1_python/          <- puntos 1 al 8 (fundamentos de Python)
├── parte2_flask/            <- puntos 9 al 20 (Flask)
├── parte3_bd_git/            <- puntos 21 al 27 (SQLite, Git, GitHub)
└── proyecto_final/            <- punto 28: Agenda de Contactos
    ├── app.py
    ├── requirements.txt
    ├── README.md
    ├── static/
    │   └── style.css
    └── templates/
        ├── base.html
        └── index.html

