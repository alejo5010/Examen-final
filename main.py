from flask import Flask, render_template, request, url_for

app = Flask(__name__)


# =======================================================
# RUTA PRINCIPAL (Menú)
# =======================================================
@app.route('/')
def index():
    """Muestra la página de inicio con los botones."""
    return render_template('index.html')


# =======================================================
# EJERCICIO 1: Cálculo de Descuento
# =======================================================
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():

    resultado = {}

    if request.method == 'POST':
        try:
            # 1. Obtener y convertir datos del formulario
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            tarros = int(request.form['tarros'])

            # 2. Definir valores fijos y calcular total sin descuento
            PRECIO_TARRO = 9000
            total_sin_descuento = tarros * PRECIO_TARRO

            # 3. Cálculo del Descuento según la edad
            porcentaje_descuento = 0.0

            if 18 <= edad <= 30:
                porcentaje_descuento = 0.15  # 15%
            elif edad > 30:
                porcentaje_descuento = 0.25  # 25%
            # Menores de 18 tienen 0% por defecto

            # 4. Cálculo Final
            monto_descuento = total_sin_descuento * porcentaje_descuento
            total_a_pagar = total_sin_descuento - monto_descuento

            # 5. Formatear y almacenar resultados para la plantilla
            resultado = {
                'nombre': nombre,
                'total_sin_descuento': f"${total_sin_descuento:,.0f}".replace(',', '.'),
                'porcentaje_descuento': int(porcentaje_descuento * 100),
                'total_a_pagar': f"${total_a_pagar:,.0f}".replace(',', '.'),
                'error': None
            }

        except (ValueError, KeyError, TypeError):
            resultado['error'] = "Error en los datos ingresados. Asegúrate de ingresar números válidos."

    # Renderiza la plantilla
    return render_template('ejercicio1.html', **resultado)


# =======================================================
# EJERCICIO 2: Login
# =======================================================
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    # Inicializa variables para la plantilla
    mensaje = None
    clase_css = None

    if request.method == 'POST':
        # 1. Base de datos simple de usuarios
        USUARIOS = {
            'juan': {'password': 'admin', 'rol': 'administrador'},
            'pepe': {'password': 'user', 'rol': 'usuario'}
        }

        # 2. Obtener datos
        usuario_ingresado = request.form.get('usuario', '').lower()
        password_ingresada = request.form.get('password', '')

        # 3. Validación de Login
        if usuario_ingresado in USUARIOS and password_ingresada == USUARIOS[usuario_ingresado]['password']:
            # Acceso concedido
            rol = USUARIOS[usuario_ingresado]['rol']
            mensaje = f"Bienvenido {rol} {usuario_ingresado}"
            clase_css = "acceso-ok"
        else:
            # Fallo en el login
            mensaje = "Usuario o contraseña no son escritas correctamente"
            clase_css = "acceso-error"

    # Renderiza la plantilla, pasando el mensaje y la clase si existen
    return render_template('ejercicio2.html', mensaje=mensaje, clase_css=clase_css)


if __name__ == '__main__':
    app.run(debug=True)