from flask import Flask, render_template, request

app = Flask(__name__)

# App web con 2 ejercicios
@app.route('/')
def index():
    return render_template('index.html')

# Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])
        totalSinDescuento = tarros * 9000
        if edad >= 18 and edad <= 30:
            descuento = totalSinDescuento * 0.15
        elif edad > 30:
            descuento = totalSinDescuento * 0.25
        else:
            descuento = 0
        totalConDescuento = totalSinDescuento - descuento
        return render_template('ejercicio1.html', nombre=nombre, edad=edad, tarros=tarros, totalSinDescuento=totalSinDescuento, descuento=descuento, totalConDescuento=totalConDescuento)
    return render_template('ejercicio1.html')

# Credenciales
USUARIOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"},
}

# Verificación de credenciales
def verificar_credenciales(nombre, password):
    usuario = USUARIOS.get(nombre)
    if usuario and usuario['password'] == password:
        return f"Bienvenido {usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"
    
# Ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip().lower()
        password = request.form['password']
        mensaje = verificar_credenciales(nombre, password)
        return render_template('ejercicio2.html', mensaje=mensaje)
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)