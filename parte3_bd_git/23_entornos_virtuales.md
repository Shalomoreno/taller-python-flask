# ================= Punto 23.  Entornos virtuales — venv =================
Un entorno virtual aísla las dependencias de cada proyecto Python. Investigue que es un entorno virtual, como crearlo con python -m venv, activarlo, instalar paquetes y generar requirements.txt.
¿Por qué investigarlo? Sin entornos virtuales, las librerias de diferentes proyectos chocan. Es una practica profesional obligatoria en todo proyecto Python.

# ---- Investigación (que es y por qué es importante) ----

# QUE ES UN ENTORNO VIRTUAL
Un entorno virtual es una carpeta que contiene una instalación independiente de Python junto con las librerías que necesita un proyecto específico. Esto permite que cada proyecto tenga sus propias dependencias sin afectar las de otros proyectos o las que están instaladas de forma global en el computador. Es importante porque evita conflictos entre las librerías de diferentes proyectos. Además, hace que los proyectos sean más fáciles de compartir con otras personas, ya que todas las dependencias quedan organizadas y es posible instalar exactamente las mismas versiones en cualquier computador.

# COMO CREARLO CON PYTHON -m venv
Para crear un entorno virtual se utiliza el módulo venv, que viene incluido en Python. Desde la terminal se ubica en la carpeta del proyecto y se ejecuta el siguiente comando:
    python -m venv nombre_del_entorno

# COMO ACTIVARLO
Es importante porque al activar el entorno garantiza que todas las librerías que se instalen o utilicen pertenezcan únicamente al proyecto actual y no a otros proyectos del sistema. Una vez creado el entorno, debe activarse antes de instalar o ejecutar librerías.
- En Windows (PowerShell):
    venv\Scripts\activate
- En Windows (Símbolo del sistema):
    venv\Scripts\activate.bat
- En Linux o macOS:
    source venv/bin/activate
Cuando el entorno está activo, normalmente aparece el nombre del entorno entre paréntesis al inicio de la terminal, por ejemplo:
(venv) C:\Users\Usuario\Proyecto>
Para salir del entorno virtual se utiliza: deactivate

# COMO INSTALAR PAQUETES
Con el entorno virtual activado, los paquetes se instalan usando pip.EJ: pip install flask
También se pueden instalar varias librerías según las necesidades del proyecto.
Para verificar los paquetes instalados: pip list
Es importante porque instalar los paquetes dentro del entorno virtual mantiene organizadas las dependencias del proyecto y evita conflictos con otras aplicaciones que utilicen versiones diferentes de las mismas librerías.

# COMO GENERAR requirements.txt
Después de instalar todas las librerías necesarias, se puede crear un archivo llamado requirements.txt con el siguiente comando:
- pip freeze > requirements.txt
Este archivo guarda la lista de todos los paquetes instalados junto con sus versiones.
Por ejemplo:
Flask==3.1.1
Jinja2==3.1.6
Werkzeug==3.1.3
click==8.2.1
itsdangerous==2.2.0

Para instalar esas mismas dependencias en otro computador se utiliza: pip install -r requirements.txt
Es importante porque el archivo requirements.txt permite que cualquier persona pueda instalar exactamente las mismas librerías y versiones utilizadas en el proyecto, asegurando que funcione de la misma manera en diferentes equipos y facilitando el trabajo en equipo y el despliegue de aplicaciones.

# Ejemplo (comandos)
```bash
# 1. Crear el entorno virtual (genera la carpeta venv/)
python -m venv venv

# 2. Activar el entorno virtual
# En Windows:
venv\Scripts\activate
# En Mac/Linux:
source venv/bin/activate

# 3. Instalar las dependencias del proyecto dentro del entorno activado
pip install flask

# 4. Generar el archivo requirements.txt con las dependencias instaladas
pip freeze > requirements.txt

# 5. Instalar esas mismas dependencias en otra maquina/entorno
pip install -r requirements.txt

# 6. Salir del entorno virtual
deactivate
```

> Importante: la carpeta `venv/` NUNCA se sube a GitHub (ver punto 27,
> archivo `.gitignore`). Cada persona que clone el repositorio debe
> crear su propio entorno virtual e instalar las dependencias con
> `pip install -r requirements.txt`.
