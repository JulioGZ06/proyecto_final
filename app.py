from flask import Flask, render_template, request, redirect, url_for, session
from modelo.dao.usuario_dao import UsuarioDAO
from modelo.dao.producto_dao import ProductoDAO

app = Flask(__name__)

app.secret_key = "clave_secreta_proyecto"

usuario_dao = UsuarioDAO()
producto_dao = ProductoDAO()

@app.route("/")
def inicio():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        nickname = request.form["nickname"]
        password = request.form["password"]

        resultado = usuario_dao.buscar_usuario(nickname, password)

        if resultado:
            session["nickname"] = resultado["nickname"]
            session["nombre"] = resultado["nombre"]

            return redirect(url_for("inicio_sesion"))

        else:
            return render_template(
                "login.html",
                mensaje="Usuario o contraseña incorrectos"
            )

    return render_template("login.html")


@app.route("/inicio_sesion")
def inicio_sesion():

    if "nickname" not in session:
        return redirect(url_for("login"))

    return render_template("inicio_sesion.html")

@app.route("/productos")
def productos():

    if "nickname" not in session:
        return redirect(url_for("login"))

    lista_productos = producto_dao.consultar_productos()

    return render_template(
        "productos.html",
        productos=lista_productos
    )
    
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)