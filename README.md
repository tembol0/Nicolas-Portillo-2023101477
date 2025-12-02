
# Ganadera El Pastizal - Sistema de Gestión de Lotes


Descripción:
Proyecto universitario para la gestión y visualización de lotes de ganado vacuno. 
El sistema permite visualizar un catálogo de animales (Terneros, Novillos, Vacas, etc.) y cuenta con un formulario de contacto para interesados que almacena la información en una base de datos MySQL.

## Tecnologías

Python (Flask)

HTML5 / CSS3

MySQL

Docker


## Instalación
1. Iniciar el repositorio con cmd desde la carpeta raíz
git init

2. Agregar TODOS los archivos (Tema-1 y Tema-2)
git add .

3. Guardar los cambios
git commit -m "Estructura final: Readme en Tema 1 y Proyecto en Tema 2"

4. Cambiar a la rama principal
git branch -M main

5. Conectar con tu repositorio remoto 
git remote add origin https://github.com/tembol0/Nicolas-Portillo-2023101477.git

6. Subir los archivos
git push -u origin main   
    
7. Instalar dependencias(Python):
   pip install flask mysql-connector-python

8. Levantar la Base de Datos en Docker:
   docker run -d --name mysql_EF -e MYSQL_ROOT_PASSWORD=root -p 3310:3306 mysql:8

9. Ejecutar el script SQL:
   - Conectarse a la BD (localhost, puerto 3310, usuario root, pass root).
   - Ejecutar el contenido del archivo `sql.txt` para crear la tabla.    