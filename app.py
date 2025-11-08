# 1 - Importar
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# "Banco de Dados" - Lista (persistencia)
lista_tarefas = [
    "Aprender HTML",
    "Lutar MMA",
    "Fazer o almoço",
    "Estudar Python"
]

# Rotas - senai.com/aluno
# Rota padrao
# GET - Listar, POST - Cadastrar
@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']

        lista_tarefas.append(nova_tarefa)

        return redirect(url_for('index'))


    return render_template("index.html", tarefas = lista_tarefas)

if __name__ == '__main__':
    app.run(debug=True)