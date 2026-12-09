import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
from modelo.dao.usuario_dao import UsuarioDAO
from modelo.dao.producto_dao import ProductoDAO

load_dotenv()

app = Flask(__name__)

secret_key = os.environ.get("SECRET_KEY")
if not secret_key:
    raise RuntimeError("Falta configurar SECRET_KEY en el archivo .env")
app.secret_key = secret_key

usuario_dao = UsuarioDAO()
producto_dao = ProductoDAO()


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "nickname" not in session:
            flash("Debes iniciar sesión para acceder a esta página.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


def validar_datos_producto(clave, descripcion, unidad, precio_str, existencia_str, validar_clave=True):
    if validar_clave:
        if not clave or len(clave) > 6:
            return False, "La clave es obligatoria y debe tener máximo 6 caracteres.", None, None

    if not descripcion or len(descripcion) > 80:
        return False, "La descripción es obligatoria y debe tener máximo 80 caracteres.", None, None

    if not unidad or len(unidad) > 10:
        return False, "La unidad es obligatoria y debe tener máximo 10 caracteres.", None, None

    try:
        precio = float(precio_str)
        if precio < 0:
            return False, "El precio no puede ser negativo.", None, None
    except (ValueError, TypeError):
        return False, "El precio debe ser un número válido.", None, None

    try:
        existencia = int(existencia_str)
        if existencia < 0:
            return False, "La existencia no puede ser negativa.", None, None
    except (ValueError, TypeError):
        return False, "La existencia debe ser un número entero válido.", None, None

    return True, "", precio, existencia


@app.route("/")
def inicio():
    return redirect(url_for("login"))


@app.route("/servicios")
@login_required
def servicios():
    return render_template("servicios.html")


@app.route("/contacto")
@login_required
def contacto():
    return render_template("contactos.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nickname = request.form.get("nickname", "").strip()
        password = request.form.get("password", "").strip()

        resultado = usuario_dao.buscar_usuario(nickname, password)

        if resultado:
            session["nickname"] = resultado["nickname"]
            session["nombre"] = resultado["nombre"]
            flash(f"Bienvenido, {resultado['nombre']}.", "bienvenida")
            return redirect(url_for("productos"))
        else:
            return render_template(
                "login.html",
                mensaje="Usuario o contraseña incorrectos."
            )

    return render_template("login.html")


@app.route("/inicio_sesion")
@login_required
def inicio_sesion():
    return render_template("inicio_sesion.html")


@app.route("/productos")
@login_required
def productos():
    clave_buscada = request.args.get("clave", "").strip()

    if clave_buscada:
        producto = producto_dao.buscar_producto(clave_buscada)
        lista_productos = [producto] if producto else []
    else:
        lista_productos = producto_dao.consultar_productos()
        # Fase 7: Reportar explícitamente si hubo fallo de conexión con PostgreSQL
        if lista_productos is None:
            flash("Error al conectar con la base de datos para consultar los productos.", "danger")
            lista_productos = []

    return render_template(
        "productos.html",
        productos=lista_productos,
        clave_buscada=clave_buscada
    )


@app.route("/productos/nuevo", methods=["GET", "POST"])
@login_required
def nuevo_producto():
    if request.method == "POST":
        clave = request.form.get("clave", "").strip().upper()
        descripcion = request.form.get("descripcion", "").strip()
        unidad = request.form.get("unidad", "").strip().upper()
        precio_str = request.form.get("precio", "").strip()
        existencia_str = request.form.get("existencia", "").strip()

        valido, error, precio, existencia = validar_datos_producto(
            clave, descripcion, unidad, precio_str, existencia_str, validar_clave=True
        )

        if not valido:
            flash(error, "danger")
            datos_previos = {
                "clave": clave,
                "descripcion": descripcion,
                "unidad": unidad,
                "precio": precio_str,
                "existencia": existencia_str
            }
            return render_template(
                "producto_form.html",
                titulo="Nuevo Producto",
                producto=datos_previos,
                modo_edicion=False
            )

        exito, mensaje = producto_dao.insertar_producto(
            clave, descripcion, unidad, precio, existencia
        )

        if exito:
            flash(mensaje, "success")
            return redirect(url_for("productos"))
        else:
            flash(mensaje, "danger")
            datos_previos = {
                "clave": clave,
                "descripcion": descripcion,
                "unidad": unidad,
                "precio": precio_str,
                "existencia": existencia_str
            }
            return render_template(
                "producto_form.html",
                titulo="Nuevo Producto",
                producto=datos_previos,
                modo_edicion=False
            )

    return render_template("producto_form.html", titulo="Nuevo Producto", modo_edicion=False)


@app.route("/productos/editar/<clave>", methods=["GET", "POST"])
@login_required
def editar_producto(clave):
    clave_limpia = clave.strip().upper()
    producto_actual = producto_dao.buscar_producto(clave_limpia)

    if not producto_actual:
        flash(f"El producto con clave '{clave_limpia}' no existe.", "danger")
        return redirect(url_for("productos"))

    if request.method == "POST":
        descripcion = request.form.get("descripcion", "").strip()
        unidad = request.form.get("unidad", "").strip().upper()
        precio_str = request.form.get("precio", "").strip()
        existencia_str = request.form.get("existencia", "").strip()

        valido, error, precio, existencia = validar_datos_producto(
            clave_limpia, descripcion, unidad, precio_str, existencia_str, validar_clave=False
        )

        if not valido:
            flash(error, "danger")
            datos_previos = {
                "clave": clave_limpia,
                "descripcion": descripcion,
                "unidad": unidad,
                "precio": precio_str,
                "existencia": existencia_str
            }
            return render_template(
                "producto_form.html",
                titulo="Editar Producto",
                producto=datos_previos,
                modo_edicion=True
            )

        exito, mensaje = producto_dao.modificar_producto(
            clave_limpia, descripcion, unidad, precio, existencia
        )

        if exito:
            flash(mensaje, "success")
            return redirect(url_for("productos"))
        else:
            flash(mensaje, "danger")
            datos_previos = {
                "clave": clave_limpia,
                "descripcion": descripcion,
                "unidad": unidad,
                "precio": precio_str,
                "existencia": existencia_str
            }
            return render_template(
                "producto_form.html",
                titulo="Editar Producto",
                producto=datos_previos,
                modo_edicion=True
            )

    precio_valor = producto_actual.get("precio")
    if isinstance(precio_valor, str):
        producto_actual["precio"] = precio_valor.replace("$", "").replace(",", "").strip()

    return render_template(
        "producto_form.html",
        titulo="Editar Producto",
        producto=producto_actual,
        modo_edicion=True
    )


@app.route("/productos/eliminar/<clave>", methods=["POST"])
@login_required
def eliminar_producto(clave):
    clave_limpia = clave.strip().upper()
    exito, mensaje = producto_dao.eliminar_producto(clave_limpia)

    if exito:
        flash(mensaje, "success")
    else:
        flash(mensaje, "danger")

    return redirect(url_for("productos"))


@app.route("/logout")
def logout():
    session.clear()
    flash("Has cerrado sesión correctamente.", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    modo_debug = os.environ.get("FLASK_DEBUG", "False").lower() == "true"
    app.run(debug=modo_debug)