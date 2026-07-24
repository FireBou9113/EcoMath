from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/sobre")
def sobre():
    return render_template('sobre.html')

@app.route("/agua")
def agua():
    return render_template("agua.html")

@app.route("/energia")
def energia():
    return render_template("energia.html")

@app.route("/resultado-agua", methods=["POST"])
def resultado_agua():

    banhos = int(request.form["banhos"])
    tempo = int(request.form["tempo"])
    maquina = int(request.form["maquina"])

    consumo_banho = banhos * tempo * 9

    consumo_maquina = (maquina * 120) / 7

    consumo_total = consumo_banho + consumo_maquina

    return render_template(
        "resultado.html",
        resultado=round(consumo_total, 1),
        tipo="agua"
    )

@app.route("/resultado-energia", methods=["POST"])
def resultado_energia():

    aparelhos = int(request.form["aparelhos"])
    horas = int(request.form["horas"])
    potencia = int(request.form["potencia"])

    consumo = aparelhos * horas * potencia / 1000

    return render_template(
        "resultado.html",
        resultado=consumo,
        tipo = 'energia'
    )

if __name__ == "__main__":
    app.run(debug=True)

