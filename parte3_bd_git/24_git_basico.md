# ================= Punto 24. Git — Control de versiones basico =================
Git registra el historial de cambios de un proyecto. Investigue los comandos basicos: git init, git add, git commit, git status, git log, y la diferencia entre el area de trabajo y el repositorio.
¿Por qué investigarlo? Git es la herramienta numero 1 del desarrollador. Permite volver a versiones anteriores, colaborar en equipo y compartir codigo.

# ---- Investigación (que es y por qué es importante) ----
Git es un sistema de control de versiones que permite registrar todos los cambios realizados en un proyecto. Cada vez que se guarda una nueva versión, Git almacena un historial para que sea posible revisar cambios, recuperar versiones anteriores y trabajar en equipo sin perder información. Es importante porque es una de las herramientas más utilizadas por los desarrolladores porque permite llevar un control del código, regresar a versiones anteriores cuando ocurre un error, colaborar con otras personas en un mismo proyecto y compartir el trabajo mediante plataformas como GitHub. Gracias a esto, el desarrollo de software es más seguro, organizado y eficiente.

# COMANDOS BASICOS
1. git init: Este comando crea un nuevo repositorio Git dentro de la carpeta del proyecto. Es el primer paso para comenzar a controlar las versiones.Es importante porque convierte una carpeta común en un proyecto administrado por Git, permitiendo comenzar a registrar todos los cambios realizados.
git init

2. git add: Este comando agrega los archivos modificados al área de preparación, indicando cuáles serán incluidos en el próximo guardado. Es importante porque permite seleccionar exactamente qué cambios se desean guardar en el siguiente commit, dando mayor control sobre el historial del proyecto.
git add archivo.py
Para agregar todos los archivos: git add .

3. git commit: Guarda de forma permanente los cambios que fueron agregados con git add. Es importante porque cada commit representa una versión del proyecto. Además, el mensaje descriptivo ayuda a recordar qué cambios se realizaron en ese momento.
git commit -m "Se agregó el formulario de registro"

4. git status: Muestra el estado actual del repositorio, indicando qué archivos fueron modificados, cuáles están preparados para guardar y cuáles aún no. Es importante porque ayuda a conocer el estado del proyecto antes de realizar un commit y evita olvidar archivos importantes.
git status

5. git log: Muestra el historial de commits realizados en el repositorio. Es importante porque permite consultar el historial de cambios, identificar quién realizó una modificación y regresar a versiones anteriores si es necesario.
git log
También existe una versión resumida: git log --oneline

# DIFERENCIA ENTRE EL AREA DE TRABAJO Y EL REPOSITORIO
Mientras que el Área de trabajo (Working Directory) es la carpeta donde se encuentran los archivos del proyecto y donde el programador realiza los cambios, en cambio el Repositorio (Repository) es el lugar donde Git almacena de forma permanente el historial de todas las versiones del proyecto. Cada vez que se ejecuta un git commit, los cambios pasan a formar parte del repositorio. Es importante comprender la diferencia ya que ayuda a entender cómo funciona Git, porque primero se modifican los archivos en el área de trabajo, luego se agregan con git add al área de preparación y finalmente se guardan en el repositorio mediante git commit. Esto permite llevar un control ordenado de las versiones y evitar guardar cambios incompletos o incorrectos.


# Ejemplo(comandos)

```bash
# Iniciar un repositorio Git en la carpeta actual
git init

# Ver el estado actual (archivos modificados, nuevos, etc)
git status

# Agregar todos los archivos modificados al area de staging
git add .

# Crear un commit (una "fotografia" guardada del proyecto)
git commit -m "Primera version del proyecto Flask"

# Ver el historial de commits de forma resumida
git log --oneline
```
Salida esperada de `git log --oneline` (ejemplo):
```
a1b2c3d Agrego ruta de productos
e4f5g6h Estructura inicial del proyecto Flask
```
