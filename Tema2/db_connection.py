import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host='localhost',       # O la IP de tu servidor de BD
            port=3310,              # El puerto que EXPUSISTE en Docker
            user='root',            # Usuario de MySQL
            password='root',        # Contraseña de MySQL
            database='ganadera_db'          # Nombre de la base de datos que crearemos
        )
        
        if conn.is_connected():
            return conn

    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None