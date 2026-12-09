# Import
from flask import Flask, render_template, request, redirect

app = Flask(__name__)


# Página de contenidos en ejecución
@app.route("/")
def index():
    return render_template("index.html")


# Habilidades dinámicas y formulario
@app.route("/", methods=["POST"])
def process_form():
    # Botones de habilidades
    button_python = request.form.get("button_python")
    button_discord = request.form.get("button_discord")
    button_html = request.form.get("button_html")
    button_db = request.form.get("button_db")

    # Formulario de comentarios (se guarda en variables)
    email = request.form.get("email")
    text = request.form.get("text")
    if email and text:
        print("Correo:", email)
        print("Comentario:", text)

    return render_template(
        "index.html",
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db,
    )


if __name__ == "__main__":
    app.run(debug=True)
