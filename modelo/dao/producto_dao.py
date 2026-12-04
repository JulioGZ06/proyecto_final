
from modelo.conexion.conexion import ConexionBD


class ProductoDAO:

    def consultar_productos(self):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return None

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM inventarios.fn_consultar_productos()"
                )
                productos = cursor.fetchall()

            return productos

        except Exception as e:
            print("Error al consultar productos:", e)
            return None

        finally:
            conexion_bd.desconectar()

    def buscar_producto(self, clave):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return None

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM inventarios.fn_buscar_producto(%s)",
                    (clave,)
                )
                producto = cursor.fetchone()

            return producto

        except Exception as e:
            print("Error al buscar producto:", e)
            return None

        finally:
            conexion_bd.desconectar()

    def insertar_producto(self, clave, descripcion, unidad, precio, existencia):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    """
                    CALL inventarios.sp_insertar_producto(
                        %s::CHAR(6),
                        %s::VARCHAR(80),
                        %s::CHAR(10),
                        %s::MONEY,
                        %s::INTEGER
                    )
                    """,
                    (clave, descripcion, unidad, str(precio), int(existencia))
                )

            conexion_bd.confirmar()
            return True

        except Exception as e:
            print("Error al insertar producto:", e)
            conexion_bd.cancelar()
            return False

        finally:
            conexion_bd.desconectar()

    def modificar_producto(self, clave, descripcion, unidad, precio, existencia):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    """
                    CALL inventarios.sp_modificar_producto(
                        %s::CHAR(6),
                        %s::VARCHAR(80),
                        %s::CHAR(10),
                        %s::MONEY,
                        %s::INTEGER
                    )
                    """,
                    (clave, descripcion, unidad, str(precio), int(existencia))
                )

            conexion_bd.confirmar()
            return True

        except Exception as e:
            print("Error al modificar producto:", e)
            conexion_bd.cancelar()
            return False

        finally:
            conexion_bd.desconectar()

    def eliminar_producto(self, clave):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False

            conexion = conexion_bd.obtener_conexion()

            with conexion.cursor() as cursor:
                cursor.execute(
                    """
                    CALL inventarios.sp_eliminar_producto(%s::CHAR(6))
                    """,
                    (clave,)
                )

            conexion_bd.confirmar()
            return True

        except Exception as e:
            print("Error al eliminar producto:", e)
            conexion_bd.cancelar()
            return False

        finally:
            conexion_bd.desconectar()
