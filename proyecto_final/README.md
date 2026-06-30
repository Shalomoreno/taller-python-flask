# Proyecto Final — Agenda de Contactos
Aplicacion web hecha con Flask y SQLite que permite gestionar una agenda de contactos. Es el proyecto integrador del Punto 28 del Taller de Investigacion Python y Flask.

## Funcionalidades

- Ver todos los contactos guardados
- Agregar un nuevo contacto (nombre, telefono, correo) mediante un
  formulario con metodo POST
- Buscar contactos por nombre
- Eliminar un contacto

## Tecnologias usadas

Flask · SQLite · Jinja2 (herencia de plantillas) · CSS propio

## Instalacion

```bash
# instalar dependencias
pip install -r requirements.txt
```

## Ejecucion

```bash
python app.py
```

Luego abrir en el navegador: <http://127.0.0.1:5000/>

La base de datos (`database/contactos.db`) se crea automaticamente la
primera vez que se ejecuta la aplicacion.

## Estructura

```
proyecto_final/
├── app.py
├── requirements.txt
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── base.html
    └── index.html
```

## Autor

[Tu Nombre Aqui] — SENA Palmira
