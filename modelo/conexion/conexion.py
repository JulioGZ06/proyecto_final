import psycopg
import os
from psycopg.rows import dict_row
from dotenv import load_dotenv


class ConexionBD:

    def __init__(self):
        self.conexion = None
        self.avisos = []

    def _registrar_aviso(self, diag):
   
        if diag.message_primary:
            self.avisos.append(diag.message_primary)

    def conectar(self):
        try:
            load_dotenv(override=True)
            self.avisos = []

            self.conexion = psycopg.connect(
                host=os.environ["DB_HOST"],
                port=os.environ.get("DB_PORT", "5432"),
                dbname=os.environ["DB_NAME"],
                user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
                row_factory=dict_row
            )

            self.conexion.add_notice_handler(self._registrar_aviso)

            print("Conexión exitosa a la base de datos.")
            return True

        except Exception as e:
            detalle = str(e).encode("ascii", "replace").decode("ascii")
            print(f"Error al conectar a la base de datos: {detalle}")
            self.conexion = None
            return False

    def desconectar(self):
        if self.conexion:
            self.conexion.close()
            self.conexion = None
            print("Conexión cerrada.")

    def obtener_conexion(self):
        return self.conexion

    def obtener_avisos(self):
        return " ".join(self.avisos).strip()

    def limpiar_avisos(self):
        self.avisos = []

    def confirmar(self):
        if self.conexion:
            self.conexion.commit()

    def cancelar(self):
        if self.conexion:
            self.conexion.rollback()