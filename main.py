from flask import Flask, render_template, request, redirect, url_for

# Inicialización de la aplicación Flask
app = Flask(__name__)

# --- Rutas de Navegación ---

@app.route('/')
def index():
    """
    Ruta principal que muestra el menú con los dos botones.
    """
    # Renderiza el menú principal (index.html)
    return render_template('index.html')

# --- Ejercicio 1: Cálculo de Descuento en Compras ---

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    """
    Maneja la visualización del formulario de compras (GET) 
    y el procesamiento de los datos (POST).
    """
    # Si la solicitud es GET, muestra el formulario.
    if request.method == 'GET':
        return render_template('ejercicio1_form.html')
    
    # Si la solicitud es POST, procesa los datos.
    if request.method == 'POST':
        try:
            # 1. Recoger y convertir los datos del formulario
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            cantidad_tarros = int(request.form['cantidad_tarros'])
            
            # 2. Definir valor y calcular total sin descuento
            VALOR_TARRO = 9000
            total_sin_descuento = cantidad_tarros * VALOR_TARRO
            
            # 3. Determinar el descuento a aplicar (Lógica de descuentos)
            descuento_porcentaje = 0.0
            
            if 18 <= edad <= 30:
                # 15% de descuento
                descuento_porcentaje = 0.15
            elif edad > 30:
                # 25% de descuento
                descuento_porcentaje = 0.25
            # Menores de 18 (edad < 18) quedan con 0% de descuento.
            
            # 4. Calcular el total final
            descuento_monto = total_sin_descuento * descuento_porcentaje
            total_a_pagar = total_sin_descuento - descuento_monto
            
            # 5. Renderizar la página de resultados
            return render_template('ejercicio1_result.html',
                                   nombre=nombre,
                                   total_sin_descuento=total_sin_descuento,
                                   descuento_monto=descuento_monto,
                                   total_a_pagar=total_a_pagar)

        except ValueError:
            # Manejo de error si los campos numéricos no son válidos
            error_message = "Error: Por favor, ingrese valores numéricos válidos para edad y cantidad."
            return render_template('ejercicio1_form.html', error=error_message)

# --- Ejercicio 2: Verificación de Usuario y Contraseña ---

# Base de datos de usuarios registrados (como se solicitó)
USUARIOS_REGISTRADOS = {
    'juan': 'admin', # Administrador
    'pepe': 'user'   # Usuario estándar
}

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    """
    Maneja el formulario de inicio de sesión y la validación de credenciales.
    """
    mensaje = None
    
    if request.method == 'POST':
        # 1. Recoger los datos del formulario
        usuario = request.form['usuario'].lower() # Convertir a minúsculas para verificación
        contrasena = request.form['contrasena']
        
        # 2. Verificar las credenciales
        if usuario in USUARIOS_REGISTRADOS and USUARIOS_REGISTRADOS[usuario] == contrasena:
            # Credenciales correctas
            if usuario == 'juan':
                mensaje = f"Bienvenido Administrador {usuario}"
            elif usuario == 'pepe':
                mensaje = f"Bienvenido Usuario {usuario}"
        else:
            # Credenciales incorrectas
            mensaje = "Usuario o contraseña incorrectos"
            
    # Renderiza el formulario, pasando el mensaje resultante
    return render_template('ejercicio2_form.html', mensaje=mensaje)


# --- Inicio del Servidor ---

if __name__ == '__main__':
    # Ejecuta la aplicación en modo debug (útil para desarrollo)
    app.run(debug=True)