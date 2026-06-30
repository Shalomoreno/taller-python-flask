"""
================= Punto 16. Herencia de plantillas — base.html y block =================
Jinja2 permite crear una plantilla base con el diseno comun y extenderla en otras paginas. Investigue {% extends %}, {% block %} y {% block content %} para reutilizar el header y footer.
¿Por qué investigarlo? Evita repetir el mismo HTML en cada pagina. Una buena estructura de templates hace el proyecto mas organizado y facil de mantener.

---- Investigación (que es y por qué es importante) ----

# {% extends %}, {% block %} y {% block content %} PARA REUTILIZAR EL HEADER Y FOOTER
La herencia de plantillas permite crear una página principal con los elementos que se repiten en todo el sitio, como el encabezado, el menú y el pie de página. Luego, las demás páginas utilizan {% extends %} para heredar esa estructura y {% block content %} para agregar únicamente su contenido. Así se evita escribir el mismo código varias veces y las plantillas quedan mejor organizadas. Es importante porque reduce la repetición de código, facilita el mantenimiento del proyecto y permite que cualquier cambio en el diseño general, como el encabezado o el pie de página, se actualice automáticamente en todas las páginas que heredan la plantilla base. Esto hace que el desarrollo sea más rápido y profesional.

- {% extends %}: Permite que una plantilla herede el diseño de otra plantilla base. De esta manera, varias páginas pueden compartir la misma estructura. EJ: {% extends "base.html" %}

- {% block %}: Define una sección de la plantilla base que puede ser reemplazada por las plantillas que la heredan.

- {% block content %}: Es un bloque donde cada plantilla hija coloca su contenido específico.

"""

# ================= EJEMPLOS =================

from flask import Flask, render_template  # Importa Flask y la función para procesar archivos HTML

app = Flask(__name__)  # Crea la instancia principal de la aplicación

@app.route("/")  # Define la ruta raíz ('/') que el usuario visitará en el navegador
def pagina():
    return render_template("pagina.html")  # Carga y muestra el archivo 'pagina.html' ubicado en la carpeta 'templates'

if __name__ == "__main__":
    app.run( debug=True)  # Inicia el servidor de desarrollo local con modo de depuración activo
