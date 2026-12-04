
from modelo.conexion.conexion import ConexionBD


class UsuarioDAO:

    def buscar_usuario(self, nickname, password):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return None

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM mantenimiento.fn_buscar_usuario(%s, %s)",
                    (nickname, password)
                )

                resultado = cursor.fetchone()

            return resultado

        except Exception as e:
            print("Error al buscar usuario:", e)
            return None

        finally:
            conexion_bd.desconectar()
