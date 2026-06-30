# Taller de Investigación — Python & Flask

**Programa:** Análisis y Desarrollo de Software / Ingeniería de Sistemas
**Centro:** SENA Palmira
**Instructor:** Mairon Antonio Salazar — Ingeniero en Sistemas — MP: 091122-0697693
**Autor:** Salomé Moreno Sánchez

Repositorio con el desarrollo completo del taller de investigación de
**28 puntos** sobre Python y Flask. Para cada punto se investigó el
concepto, se explicó con palabras propias y se construyó un ejemplo de
código funcional.

## Tecnologías usadas

Python 3 · Flask · HTML5 · CSS3 · Jinja2 · SQLite · Git · GitHub

## Instalación

```bash
# Clonar el repositorio
git clone https://github.com/usuario/taller-python-flask.git
cd taller-python-flask

# Crear y activar un entorno virtual (ver punto 23)
python -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate

# Instalar las dependencias
pip install -r requirements.txt
```

## Cómo ejecutar cada parte

```bash
# Parte 1 - scripts de Python (no requieren Flask)
python parte1_python/01_variables.py
python parte1_python/02_condicionales.py
# ... y asi con cada archivo hasta 08_clases.py

# Parte 2 - cada subcarpeta es una app de Flask independiente
cd parte2_flask/10_hola_flask
python app.py
# Abrir http://127.0.0.1:5000/
# (repetir entrando a cada carpeta del 10 al 20)

# Parte 3 - SQLite y Flask+SQLite
python parte3_bd_git/21_sqlite.py
cd parte3_bd_git/22_flask_sqlite_crud
python app.py

# Proyecto final integrador (Punto 28)
cd proyecto_final
python app.py
# Abrir http://127.0.0.1:5000/
```

## Estructura del repositorio

```
taller-python-flask/
├── README.md                  <- este archivo
├── .gitignore
├── requirements.txt
│
├── parte1_python/             <- Puntos 1 al 8: fundamentos de Python
│   ├── 01_variables.py
│   ├── 02_condicionales.py
│   ├── 03_ciclos.py
│   ├── 04_funciones.py
│   ├── 05_listas_tuplas_diccionarios.py
│   ├── 06_manejo_archivos.py
│   ├── 07_manejo_exceociones.py
│   └── 08_programacion_orientada_objetos.py
│
├── parte2_flask/               <- Puntos 9 al 20: Flask
│   ├── 09_instalacion.md
│   ├── 10_hola_flask/
│   ├── 11_rutas_decoradores/
│   ├── 12_plantillas_jinja2/
│   ├── 13_formularios_post/
│   ├── 14_variables_url/
│   ├── 15_archivos_estaticos/
│   ├── 16_herencia_plantillas/
│   ├── 17_redireccionamiento/
│   ├── 18_manejo_errores/
│   ├── 19_sesiones/
│   └── 20_api_json/
│
├── parte3_bd_git/                <- Puntos 21 al 27: SQLite, Git y GitHub
│   ├── 21_sqlite.py
│   ├── 22_flask_sqlite_crud/
│   ├── 23_entornos_virtuales.md
│   ├── 24_git_basico.md
│   ├── 25_github.md
│   ├── 26_estructura_proyecto.md
│   └── 27_gitignore.md
│
└── proyecto_final/                  <- Punto 28: Proyecto Integrador
    ├── database/
    ├── static/
    ├── templates/
    ├── app.py                       (Agenda de Contactos)
    ├── README.md
    └── requeriments.txt
```

## Índice de los 28 puntos

| # | Tema | Código |
|---|------|--------|
| 1 | Variables y tipos de datos | `parte1_python/01_variables.py` |
| 2 | Estructuras de control (if/elif/else) | `parte1_python/02_condicionales.py` |
| 3 | Ciclos (for/while) | `parte1_python/03_ciclos.py` |
| 4 | Funciones | `parte1_python/04_funciones.py` |
| 5 | Listas, tuplas y diccionarios | `parte1_python/05_listas_tuplas_diccionarios.py` |
| 6 | Manejo de archivos | `parte1_python/06_manejo_archivos.py` |
| 7 | Manejo de excepciones | `parte1_python/07_manejo_exceociones.py` |
| 8 | Programación orientada a objetos | `parte1_python/08_programacion_orientada_objetos.py` |
| 9 | Qué es Flask / instalación | `parte2_flask/09_instalacion.md` |
| 10 | Primera app Flask | `parte2_flask/10_hola_flask/` |
| 11 | Rutas y decoradores | `parte2_flask/11_rutas_decoradores/` |
| 12 | Plantillas Jinja2 | `parte2_flask/12_plantillas_jinja2/` |
| 13 | Formularios y método POST | `parte2_flask/13_formularios_post/` |
| 14 | Variables de URL y query params | `parte2_flask/14_variables_url/` |
| 15 | Archivos estáticos | `parte2_flask/15_archivos_estaticos/` |
| 16 | Herencia de plantillas | `parte2_flask/16_herencia_plantillas/` |
| 17 | Redireccionamiento y url_for | `parte2_flask/17_redireccionamiento/` |
| 18 | Manejo de errores 404/500 | `parte2_flask/18_manejo_errores/` |
| 19 | Sesiones (flask.session) | `parte2_flask/19_sesiones/` |
| 20 | API REST con JSON | `parte2_flask/20_api_json/` |
| 21 | SQLite con Python | `parte3_bd_git/21_sqlite.py` |
| 22 | Flask + SQLite (CRUD) | `parte3_bd_git/22_flask_sqlite_crud/` |
| 23 | Entornos virtuales (venv) | `parte3_bd_git/23_entornos_virtuales.md` |
| 24 | Git básico | `parte3_bd_git/24_git_basico.md` |
| 25 | GitHub | `parte3_bd_git/25_github.md` |
| 26 | Estructura de proyecto Flask | `parte3_bd_git/26_estructura_proyecto.md` |
| 27 | .gitignore y README.md | `parte3_bd_git/27_gitignore.md` |
| 28 | **Proyecto final: Agenda de Contactos** | `proyecto_final/` |

## Proyecto Final — Agenda de Contactos

Aplicación web con Flask + SQLite + Jinja2 + CSS propio que permite:
ver, agregar, buscar y eliminar contactos. Ver instrucciones detalladas
en [`proyecto_final/README.md`](./proyecto_final/README.md).

## Autor
Salomé Moreno Sánchez - Palmira
