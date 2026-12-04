
from modelo.dao.usuario_dao import UsuarioDAO


dao = UsuarioDAO()

nickname = input("Ingresa tu usuario: ")
password = input("Ingresa tu contraseña: ")

resultado = dao.buscar_usuario(nickname, password)

if resultado:
    print("\nUsuario validado correctamente.")
    print("Nickname:", resultado["nickname"])
    print("Nombre:", resultado["nombre"])
else:
    print("\nUsuario o contraseña incorrectos.")
