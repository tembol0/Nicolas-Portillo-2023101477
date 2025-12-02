from flask import Flask, render_template, request, redirect, url_for, flash
from db_connection import get_db_connection
import mysql.connector

app = Flask(__name__)
app.secret_key = 'clave_secreta_ganadera'

@app.route('/')
def dashboard():
    lotes = [
        {
            "categoria": "Ternero",
            "descripcion": "Ejemplar joven con excelente desarrollo inicial. Ideal para iniciar procesos de recría con alta ganancia de peso.",
            "cantidad": 50,
            "precio": "2.500.000 Gs",
            "img": "ternero.jpg" 
        },
        {
            "categoria": "Novillito",
            "descripcion": "Macho en etapa de crecimiento y desarrollo muscular. Estructura ósea lista para transición a engorde intensivo o pastoril.",
            "cantidad": 30,
            "precio": "3.800.000 Gs",
            "img": "novillito.jpg"
        },
        {
            "categoria": "Novillo",
            "descripcion": "Animal desarrollado con estructura completa. Listo para etapas finales de terminación con excelente rendimiento en gancho.",
            "cantidad": 20,
            "precio": "5.000.000 Gs",
            "img": "novillo.jpg"
        },
        {
            "categoria": "Vaquillona",
            "descripcion": "Hembra joven seleccionada por su aptitud reproductiva. Lista para primer servicio o entore con garantía de fertilidad.",
            "cantidad": 40,
            "precio": "4.200.000 Gs",
            "img": "vaquillona.jpg"
        },
        {
            "categoria": "Vaca",
            "descripcion": "Hembra adulta de buen porte y habilidad materna probada. Ideal para reposición de plantel o cría inmediata.",
            "cantidad": 15,
            "precio": "6.000.000 Gs",
            "img": "vaca.jpg"
        },
        {
            "categoria": "Toro",
            "descripcion": "Reproductor seleccionado por su genética superior y conformación física. Garantía de mejora para su rodeo.",
            "cantidad": 5,
            "precio": "9.000.000 Gs",
            "img": "toro.jpg"
        }
    ]
    return render_template('dashboard.html', lotes=lotes)

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/subscribe', methods=['POST'])
def subscribe():
    if request.method == 'POST':
        # Obtenemos los campos del nuevo formulario
        nombre_apellido = request.form['nombre_apellido']
        correo = request.form['correo']
        cel = request.form['cel']
        horario = request.form['horario']

        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO interesados (nombre_apellido, correo, celular, horario_contacto) VALUES (%s, %s, %s, %s)"
            try:
                cursor.execute(query, (nombre_apellido, correo, cel, horario))
                conn.commit()
                flash("¡Datos enviados! Nos contactaremos contigo.", "success")
            except mysql.connector.Error as err:
                flash(f"Error al guardar: {err}", "error")
            finally:
                cursor.close()
                conn.close()
        else:
            flash("Error de conexión a la base de datos.", "error")

        return redirect(url_for('dashboard'))

if __name__ == '__main__':
    # Puerto estándar de Flask es 5000. Accessible desde cualquier IP.
    app.run(debug=True, host='0.0.0.0', port=5000)