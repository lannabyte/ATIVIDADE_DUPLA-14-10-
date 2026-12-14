from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/parceiros')
def parceiros():
    return render_template('parceiros.html')

if __name__ == '__main__':
    app.run(debug=True)