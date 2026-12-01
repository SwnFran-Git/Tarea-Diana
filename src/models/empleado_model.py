from typing import List, Dict, Any, Optional
from database.conexion_bd import ConexionBD
from models.entities.empleado import Empleado
from exceptions.biblioteca_exceptions import BibliotecaException



class EmpleadoModel:
    """Capa DAO: Responsable exclusivo del acceso a datos para la entidad Empleado."""

    @staticmethod

    def registrar(empleado: Empleado) -> int:
        conexion = None

        cursor = None

        try:

            conexion = ConexionBD.obtener_conexion()

            cursor = conexion.cursor()

            parametros = (

                empleado.numero_documento,
                empleado.nombres,
                empleado.apellidos,
                empleado.nombre_usuario,
                empleado.clave_hash,
                empleado.rol_id,
                empleado.codigo_empleado,
                empleado.cargo,
                empleado.turno,
                0

            )


            resultado = cursor.callproc('sp_empleado_registrar', parametros)
            conexion.commit()

            return resultado[9]


        except Exception as error:

            if conexion and conexion.is_connected():

                conexion.rollback()

            raise BibliotecaException(f"Error transaccional al registrar empleado: {error}")

        finally:

            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()



    @staticmethod
    def obtener_por_id(id_usuario: int) -> Optional[Dict[str, Any]]:

        conexion = None

        cursor = None

        try:

            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_empleado_obtener_por_id', (id_usuario,))

            for resultado in cursor.stored_results():
                return resultado.fetchone()


            return None

        except Exception as error:

            raise BibliotecaException(f"Error al consultar colaborador por ID: {error}")

        finally:

            if cursor:

                cursor.close()

            if conexion and conexion.is_connected():

                conexion.close()




    @staticmethod
    def actualizar(empleado: Empleado) -> bool:

        conexion = None
        cursor = None

        try:

            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (

                empleado.id_usuario,
                empleado.numero_documento,
                empleado.nombres,
                empleado.apellidos,
                empleado.nombre_usuario,
                empleado.clave_hash,
                empleado.rol_id,
                empleado.codigo_empleado,
                empleado.cargo,
                empleado.turno

            )
            cursor.callproc('sp_empleado_actualizar', parametros)

            conexion.commit()

            return True

        except Exception as error:
            if conexion and conexion.is_connected():

                conexion.rollback()

            raise BibliotecaException(f"Falla transaccional al actualizar: {error}")

        finally:

            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():

                conexion.close()


    @staticmethod
    def listar(criterio: str = "") -> List[Dict[str, Any]]:

        conexion = None

        cursor = None
        try:

            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_empleados_listar', (criterio,))

            for resultado in cursor.stored_results():
                return resultado.fetchall()

            return []

        except Exception as error:

            raise BibliotecaException(f"Error al listar empleados: {error}")

        finally:

            if cursor:

                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()


    @staticmethod

    def eliminar(id_usuario: int, logico: bool = True) -> bool:
        conexion = None
        cursor = None

        try:
            conexion = ConexionBD.obtener_conexion()

            cursor = conexion.cursor()

            if logico:
                cursor.callproc('sp_empleado_eliminar_logico', (id_usuario,))

            else:
                cursor.callproc('sp_empleado_eliminar_fisico', (id_usuario,))

            conexion.commit()


            return True

        except Exception as error:

            if conexion and conexion.is_connected():
                conexion.rollback()

            if "1451" in str(error) or "foreign key" in str(error).lower():

                raise BibliotecaException(

                    "Integridad Referencial: No se puede eliminar físicamente porque el empleado "

                    "tiene operaciones históricas vinculadas. Utilice la baja lógica."


                )

            raise BibliotecaException(f"Error al eliminar colaborador: {error}")

        finally:

            if cursor:

                cursor.close()

            if conexion and conexion.is_connected():

                conexion.close()


    @staticmethod

    def obtener_estadisticas_dashboard(rol_id: int, turno: str, solo_activos: int) -> dict:

        """

        Ejecuta el SP de agregación y retorna un diccionario con los 6 indicadores:

        total_personal, total_activos, total_inactivos, turno_manana, turno_tarde, turno_noche.

        """

        conexion = None

        cursor = None

        try:

            conexion = ConexionBD.obtener_conexion()

            # dictionary=True hace que MySQL devuelva cada fila como un diccionario {'columna': valor}

            cursor = conexion.cursor(dictionary=True)


            parametros = (rol_id, turno, solo_activos)

            cursor.callproc('sp_dashboard_estadisticas_personal', parametros)


            for resultado in cursor.stored_results():

                fila = resultado.fetchone()

                return fila if fila else {}

            return {}

        except Exception as error:

            raise BibliotecaException(f"Error en DAO al consultar estadísticas: {error}")

        finally:

            # Regla de oro en producción: cerrar siempre cursor y conexión en finally

            if cursor:

                cursor.close()

            if conexion and conexion.is_connected():

                conexion.close()


    