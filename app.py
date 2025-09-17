from flask import Flask, render_template

app = Flask(__name__) 


agenda_semanal = {
    "Lunes": ["Matemáticas", "Física"],
    "Martes": ["Química", "Historia"],
    "Miércoles": ["Literatura", "Matemáticas"],
    "Jueves": ["Biología", "Geografía"],
    "Viernes": ["Lengua", "Física"],
    "Sábado": [],
    "Domingo": []
}

@app.route('/agenda') 
def mostrar_agenda():
    return render_template('agenda.html', agenda=agenda_semanal)

if __name__ == '__main__':
    app.run(debug=True) 