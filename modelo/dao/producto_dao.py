from modelo.conexion.conexion import ConexionBD


class ProductoDAO:

    def _limpiar_producto(self, fila):
        if not fila:
            return None
        producto = dict(fila)
        if "clave" in producto and producto["clave"]:
            producto["clave"] = producto["clave"].strip()
        if "unidad" in producto and producto["unidad"]:
            producto["unidad"] = producto["unidad"].strip()
        return producto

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
                filas = cursor.fetchall()

            return [self._limpiar_producto(f) for f in filas]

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
                    "SELECT * FROM inventarios.fn_buscar_producto(%s::CHAR(6))",
                    (clave.strip(),)
                )
                fila = cursor.fetchone()

            return self._limpiar_producto(fila)

        except Exception as e:
            print("Error al buscar producto:", e)
            return None

        finally:
            conexion_bd.desconectar()

    def insertar_producto(self, clave, descripcion, unidad, precio, existencia):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False, "No se pudo conectar a la base de datos."

            conexion = conexion_bd.obtener_conexion()
            conexion_bd.limpiar_avisos()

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
            aviso = conexion_bd.obtener_avisos() or "Producto registrado correctamente."
            return True, aviso

        except Exception as e:
            print("Error al insertar producto:", e)
            conexion_bd.cancelar()
            # Extrae el mensaje principal de PostgreSQL si existe
            mensaje_error = getattr(getattr(e, "diag", None), "message_primary", None) or str(e)
            return False, f"Error al insertar producto: {mensaje_error}"

        finally:
            conexion_bd.desconectar()

    def modificar_producto(self, clave, descripcion, unidad, precio, existencia):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False, "No se pudo conectar a la base de datos."

            conexion = conexion_bd.obtener_conexion()
            conexion_bd.limpiar_avisos()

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
            aviso = conexion_bd.obtener_avisos() or "Producto modificado correctamente."
            return True, aviso

        except Exception as e:
            print("Error al modificar producto:", e)
            conexion_bd.cancelar()
            mensaje_error = getattr(getattr(e, "diag", None), "message_primary", None) or str(e)
            return False, f"Error al modificar producto: {mensaje_error}"

        finally:
            conexion_bd.desconectar()

    def eliminar_producto(self, clave):
        conexion_bd = ConexionBD()

        try:
            if not conexion_bd.conectar():
                return False, "No se pudo conectar a la base de datos."

            conexion = conexion_bd.obtener_conexion()
            conexion_bd.limpiar_avisos()

            with conexion.cursor() as cursor:
                cursor.execute(
                    """
                    CALL inventarios.sp_eliminar_producto(%s::CHAR(6))
                    """,
                    (clave.strip(),)
                )

            conexion_bd.confirmar()
            aviso = conexion_bd.obtener_avisos() or "Producto eliminado correctamente."
            return True, aviso

        except Exception as e:
            print("Error al eliminar producto:", e)
            conexion_bd.cancelar()
            mensaje_error = getattr(getattr(e, "diag", None), "message_primary", None) or str(e)
            return False, f"Error al eliminar producto: {mensaje_error}"

        finally:
            conexion_bd.desconectar()