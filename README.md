Este proyecto es una aplicación de consola desarrollada en Python que permite administrar una base de datos de alumnos utilizando SQLite como motor de almacenamiento y una interfaz visual mejorada con Colorama.

El sistema permite:

Registrar nuevos alumnos

Mostrar la lista completa de alumnos almacenados

Eliminar alumnos

Validar datos ingresados

Presentar un menú principal con colores para una experiencia más agradable

📂 Estructura del Proyecto
📦 Proyecto
 ┣ 📜 menu.py               → Contiene la función principal del menú
 ┣ 📜 sql3.py               → Funciones de base de datos (alta, muestra, eliminación)
 ┣ 📜 database.db           → Base de datos SQLite generada automáticamente
 ┣ 📜 README.md

🚀 Características Principales
✔ Base de Datos SQLite

El sistema crea automáticamente una tabla alumnos con los siguientes campos:

ID (autoincremental)

Nombre

Apellido

Edad

Curso

Mail (único y validado)

✔ Validaciones

Incluye validaciones para:

Campos vacíos

Edad (entre 18 y 100 años)

Email en formato válido

IDs existentes para eliminar

✔ Interfaz de Consola con Colorama

Se utilizan colores para:

Mensajes de error

Mensajes de éxito

Títulos

Opciones del menú

Advertencias

Bordes y decoración

Esto mejora la legibilidad y hace el programa mucho más amigable.

🎨 Menú Principal

El menú ofrece estas opciones:

Registrar nuevo alumno

Mostrar lista de alumnos

Salir del sistema

Cada opción limpia la pantalla (cls) y muestra mensajes estilizados con Colorama.

🛠 Requisitos

Asegurate de tener instalados los módulos necesarios:

pip install colorama


SQLite viene incluido por defecto en Python.

▶ Ejecución

Solo necesitás ejecutar tu script principal (por ejemplo menu.py):

python menu.py

📌 Funciones Principales
✏ Agregar_Alumno(conexion)

Registra un nuevo alumno con validación de datos.

👀 mostrar_Alumno(conexion)

Lista todos los alumnos o elimina uno mediante su ID.

🎛 menu(conexion)

Controla el flujo del programa y muestra las opciones principales.

📄 Base de Datos

La tabla creada es:

CREATE TABLE IF NOT EXISTS alumnos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Nombre TEXT NOT NULL,
    Apellido TEXT NOT NULL,
    Edad INTEGER CHECK (Edad>=18 AND Edad<100),
    Curso TEXT NOT NULL,
    Mail TEXT UNIQUE CHECK(Mail LIKE '%@%')
);

🧩 Tecnologías Usadas

Python 3

SQLite3

Colorama (para estética en terminal)

OS (para limpieza de pantalla)

Tkinter (importado, aunque no usado en el menú)

📚 Objetivo del Proyecto

Este sistema sirve como práctica para:

Manejo de SQLite

Construcción de menús interactivos

Validación de datos

Uso de colores en consola

Diseño de aplicaciones CRUD básicas