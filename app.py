from flask import Flask, render_template, request, redirect

app = Flask(__name__)

evento = {
    "nombre": "TechFest 2026",
    "fecha": "20 Abril 2026",
    "lugar": "La Paz",
    "descripcion": "Evento de tecnología para estudiantes"
}

participantes = []

@app.route('/')
def inicio():
    return render_template('index.html', evento=evento, participantes=participantes)

@app.route('/registro')
def registro():
    return render_template('registro.html')

@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    correo = request.form['correo']
    celular = request.form['celular']

    participantes.append({
        "nombre": nombre,
        "correo": correo,
        "celular": celular
    })

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)