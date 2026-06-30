# ================= Punto 25. GitHub — Subir el proyecto al repositorio remoto =================
GitHub es la plataforma donde se publican los repositorios Git. Investigue como crear un repositorio en GitHub, conectarlo al repositorio local con git remote add origin, y subir cambios con git push.
¿Por qué investigarlo? GitHub es el portafolio del desarrollador. Los reclutadores revisan GitHub para ver proyectos reales. Es obligatorio en la industria.

# ---- Investigación (que es y por qué es importante) ----
GitHub es una plataforma en línea donde se almacenan y comparten proyectos que utilizan Git como sistema de control de versiones. Permite guardar una copia del proyecto en internet, colaborar con otros desarrolladores y mantener un respaldo del código. Es importante porque facilita el trabajo en equipo, permite compartir proyectos con otras personas y mantener una copia segura del código. Además, muchas empresas y reclutadores revisan los perfiles de GitHub para conocer los proyectos realizados por un desarrollador y evaluar su experiencia.

# COMO CREAR UN REPOSITORIO EN GITHUB
Para crear un repositorio en GitHub se siguen estos pasos:
1. Ingresar a la cuenta de GitHub.
2. Hacer clic en New repository.
3. Escribir un nombre para el repositorio.
4. Elegir si será público o privado.
5. Hacer clic en Create repository.
Después de crearlo, GitHub mostrará las instrucciones para conectarlo con el proyecto que está en el computador.

# COMO CONECTARLO AL REPOSITORIO LOCAL CON  git remote add origin
1. Se crea el repositorio local con Git (si aún no existe):
git init

2. Luego se conecta con el repositorio creado en GitHub mediante el comando:
git remote add origin https://github.com/usuario/nombre-del-repositorio.git

3. Para comprobar que la conexión quedó correctamente configurada:
git remote -v

# COMO SUBIR LOS CAMBIOS CON git push
Antes de subir los cambios es necesario agregarlos y crear un commit.

git add .
git commit -m "Primer commit"

Si es la primera vez que se envía el proyecto al repositorio remoto, se utiliza:
git push -u origin main

En algunos proyectos la rama principal puede llamarse master:
git push -u origin master

Después del primer envío, para subir nuevos cambios solo es necesario ejecutar:
git push


# Ejemplo(comandos)

```bash
# 1. Crear un repositorio vacio en github.com llamado "taller-python-flask"

# 2. Conectar el repositorio local con el remoto de GitHub
git remote add origin https://github.com/usuario/taller-python-flask.git

# 3. Renombrar la rama principal a "main" (estandar actual de GitHub)
git branch -M main

# 4. Subir el codigo por primera vez
git push -u origin main

# 5. Para futuros cambios, ya no es necesario "-u origin main"
git add .
git commit -m "Agrego ruta de productos"
git push
```
