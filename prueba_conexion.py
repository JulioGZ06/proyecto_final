from modelo.conexion.conexion import ConexionBD

conexion = ConexionBD()

if conexion.conectar():
    print("La conexión funciona correctamente.")

    conexion.desconectar()
else:
    print("No se pudo conectar con la base de datos.")