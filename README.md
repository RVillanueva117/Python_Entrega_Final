# AppCoder

AppCoder es una aplicación web desarrollada con Django que permite gestionar cursos, alumnos y profesores, incluyendo funciones de búsqueda, alta, modificación, eliminación y visualización de datos.
En esta versión, además de la clase Curso creada inicialmente, se incorporaron las clases Alumno y Profesor en models.py.
La aplicación cuenta con formularios personalizados para la inserción y edición de datos, así como con las correspondientes vistas (views.py), rutas (urls.py) y plantillas (templates) que ofrecen una experiencia de navegación mejorada.
También se implementó un sistema de autenticación de usuarios que incluye registro, inicio y cierre de sesión, edición de perfil y control de acceso a las secciones, junto con una página de error 404 personalizada.

## 🚀 Funcionalidades

- **Gestión de Cursos**: Alta, baja, modificación y listado.
- **Gestión de Profesores y Alumnos**: Alta, baja, modificación y listado.
- **Autenticación de usuarios**:
  - Registro (Sign Up)
  - Inicio de sesión (Login)
  - Cierre de sesión (Logout)
  - Edición de perfil
- **Control de acceso**: Contenido visible según si el usuario está logueado o no.
- **Manejo de errores personalizados**:
  - Página 404 (no encontrado)

## 🛠️ Tecnologías utilizadas

- [Python 3.13](https://www.python.org/)
- [Django 5.2](https://www.djangoproject.com/)
- [SQLite3](https://www.sqlite.org/index.html)
- [Bootstrap 5](https://getbootstrap.com/)

## 🧰 Requisitos

- Python 3.8 o superior
- pip
- virtualenv (opcional pero recomendado)

## 🧑‍💻 Autor
Rodrigo Villanueva
