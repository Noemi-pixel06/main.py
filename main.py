from flask import Flask, render_template

app = Flask(__name__)

consumo_actual = 0 
@app.route("/")
def inicio():
    return render_template("index.html", nombre="Casa Eco", consumo=0)

@app.route("/calcular/<int:valor>")
def calcular(valor):
    global consumo_actual
    consumo = valor * 10
    consumo_actual = consumo

    return render_template("index.html", nombre="Casa Eco", consumo=consumo)

@app.route("/panel")
def panel():
    consumo = max(consumo_actual - 20, 0)

    return render_template("index.html", nombre="Casa Eco", consumo=consumo)

if __name__ == "__main__":
    app.run(debug=True)

