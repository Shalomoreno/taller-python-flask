# ================= Punto 27. Archivo .gitignore y README.md =================
El .gitignore evita subir archivos innecesarios a GitHub. El README.md documenta el proyecto. Investigue que archivos ignorar en Python/Flask (venv/, __pycache__, .db) y como escribir un README profesional en Markdown.
¿Por qué investigarlo? Sin .gitignore se sube el entorno virtual y archivos temporales. Sin README el proyecto no se entiende. Ambos son obligatorios en proyectos profesionales.

# ---- Investigación (que es y por qué es importante) ----
El archivo .gitignore indica a Git qué archivos o carpetas no deben incluirse en el repositorio. Esto evita subir archivos temporales, configuraciones personales o elementos que pueden generarse nuevamente.

El archivo README.md es el documento principal del proyecto. Se escribe utilizando Markdown, un lenguaje sencillo que permite dar formato al texto con títulos, listas, tablas, enlaces e imágenes. En él se explica qué hace el proyecto, cómo instalarlo y cómo utilizarlo.

Esto es importante porque ambos archivos son fundamentales en un proyecto profesional. El .gitignore mantiene el repositorio limpio y evita compartir archivos innecesarios o privados. El README.md facilita que cualquier persona comprenda el proyecto, pueda instalarlo y ejecutarlo correctamente. Por esta razón, son considerados elementos obligatorios en la mayoría de los proyectos desarrollados con Python y Flask.

# QUE ARCHIVOS IGNORAR
En proyectos de Python y Flask es recomendable ignorar archivos y carpetas que no forman parte del código fuente. Es importante porque ignorar estos archivos evita subir información innecesaria, reduce el tamaño del repositorio y protege datos sensibles. Además, hace que el proyecto sea más limpio y fácil de compartir con otros desarrolladores.

Ejemplo de un archivo .gitignore:
# Entorno virtual
venv/ -> contiene el entorno virtual del proyecto. No es necesario subirlo porque cada persona puede crearlo nuevamente.
# Caché de Python
__pycache__/ -> almacena archivos temporales generados automáticamente por Python para mejorar el rendimiento.
*.pyc -> archivos compilados de Python que también se generan automáticamente.
# Base de datos SQLite
*.db -> archivos de bases de datos SQLite, que normalmente contienen información local del proyecto.
# Variables de entorno
.env -> guarda variables de entorno, como contraseñas o claves de acceso, por lo que no deben compartirse.
# Configuración de VS Code
.vscode/ -> contiene configuraciones personales del editor Visual Studio Code.

# COMO ESCRIBIR UN README PROFESIONAL EN Markdown
Un README.md debe explicar de forma clara el proyecto para que cualquier persona pueda entenderlo y utilizarlo.Es importante porque un README profesional permite que cualquier persona comprenda rápidamente el proyecto, conozca sus funciones y pueda instalarlo sin dificultades. También mejora la presentación del repositorio en GitHub y demuestra buenas prácticas de documentación, algo muy valorado tanto en proyectos académicos como en el ámbito profesional. Generalmente incluye los siguientes apartados:

# Agenda de Contactos

## Descripción
Aplicación desarrollada con Flask y SQLite para administrar contactos mediante operaciones CRUD.

## Tecnologías utilizadas
- Python
- Flask
- SQLite
- HTML
- CSS

## Requisitos
- Python 3
- Flask

## Instalación

pip install -r requirements.txt

## Ejecución

python app.py

## Autor
Nombre del estudiante
Explicación
Título: nombre del proyecto.
Descripción: explica cuál es el objetivo de la aplicación.
Tecnologías utilizadas: muestra las herramientas empleadas en el desarrollo.
Requisitos: indica qué se necesita para ejecutar el proyecto.
Instalación: explica cómo instalar las dependencias.
Ejecución: muestra el comando para iniciar la aplicación.
Autor: identifica al creador del proyecto.

