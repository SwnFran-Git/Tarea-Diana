import csv
from pathlib import Path
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QHeaderView ,QFileDialog
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QBrush , QIcon 
from PySide6.QtCore import QSize
# 1. Importamos la interfaz precompilada desde Qt Designer
from views.ui.frm_empleado_reporte_ui import Ui_Form

# 2. Importamos los controladores de negocio (Arquitectura MVC + DAO)
from controllers.empleado_controller import EmpleadoController
from controllers.rol_controller import RolController
from exceptions.biblioteca_exceptions import BibliotecaException


class EmpleadoReporteView(QWidget, Ui_Form):
    """
    Vista optimizada de Consultas y Reportes de Personal.
    Implementa patrón Debounce, sincronización tabla-consulta y UX visual.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        ruta_iconos = Path(__file__).resolve().parent.parent / "assets" / "icons"
        icono_excel = ruta_iconos / "excel.png"
        if icono_excel.exists():
             self.btn_exportar.setText("")
             self.btn_exportar.setIcon(QIcon(str(icono_excel)))
             self.btn_exportar.setIconSize(QSize(24, 24))
        self.btn_exportar.setToolTip("Exportar resultados filtrados a Excel (CSV)")
        self.btn_exportar.setStyleSheet("""

         QPushButton { background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; }

         QPushButton:hover { background-color: #dcfce7; border: 1px solid #16a34a; }

            """)

        # Instanciamos los controladores
        self._controlador_emp = EmpleadoController()
        self._controlador_rol = RolController()

        # Configuramos comportamiento inicial de la grilla y caja de búsqueda
        self._configurar_cabeceras()
        self.txt_buscar.setClearButtonEnabled(True)

        # --- OPTIMIZACIÓN 1: Temporizador Debounce (450 ms) ---
        self._timer_busqueda = QTimer(self)
        self._timer_busqueda.setSingleShot(True)
        self._timer_busqueda.timeout.connect(self._aplicar_filtros)

        # --- SINCRONIZACIÓN DINÁMICA INICIAL ---
        self._cargar_combo_roles()

        # --- CONEXIÓN DE EVENTOS DE FILTRADO ---
        self.cbo_rol.currentIndexChanged.connect(self._aplicar_filtros)
        self.cbo_turno.currentIndexChanged.connect(self._aplicar_filtros)
        self.chk_activos.stateChanged.connect(self._aplicar_filtros)
        self.txt_buscar.textChanged.connect(self._al_escribir_busqueda)
        self.btn_limpiar.clicked.connect(self._limpiar_todos_los_filtros)

        # --- CONEXIÓN DE LA TABLA A CONSULTAS DINÁMICAS ---
        self.tbl_reporte.itemSelectionChanged.connect(self._al_seleccionar_fila)

        # Carga inicial de datos
        self._aplicar_filtros()
        
        self.btn_exportar.clicked.connect(self._exportar_a_excel)

    def _configurar_cabeceras(self):
        """Ajusta el ancho responsivo de las 7 columnas de la tabla."""
        cabecera = self.tbl_reporte.horizontalHeader()
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # Código
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)  # DNI
        cabecera.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)           # Apellidos y Nombres
        cabecera.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)  # Cargo
        cabecera.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # Turno
        cabecera.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)  # Rol
        cabecera.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)  # Estado

    def _cargar_combo_roles(self):
        """Sincroniza dinámicamente el desplegable de roles desde MySQL."""
        try:
            roles = self._controlador_rol.obtener_roles()
            self.cbo_rol.clear()
            self.cbo_rol.addItem("-- Todos los Roles --", 0)
            for r in roles:
                self.cbo_rol.addItem(r.nombre_rol, r.id_rol)
        except BibliotecaException as error:
            QMessageBox.critical(self, "Error de Sincronización", f"No se pudo cargar roles: {error}")

    def _al_escribir_busqueda(self):
        """Patrón Debounce: reinicia el reloj en cada pulsación de tecla."""
        self._timer_busqueda.start(450)

    def _limpiar_todos_los_filtros(self):
        """Restablece todos los controles de filtro sin disparar consultas redundantes."""
        self._timer_busqueda.stop()

        # Bloqueamos señales temporalmente para evitar 4 llamadas seguidas a MySQL
        for control in (self.cbo_rol, self.cbo_turno, self.chk_activos, self.txt_buscar):
            control.blockSignals(True)

        self.cbo_rol.setCurrentIndex(0)
        self.cbo_turno.setCurrentIndex(0)
        self.chk_activos.setChecked(False)
        self.txt_buscar.clear()

        for control in (self.cbo_rol, self.cbo_turno, self.chk_activos, self.txt_buscar):
            control.blockSignals(False)

        # Ejecutamos una única consulta limpia
        self._aplicar_filtros()

    def _aplicar_filtros(self):
        """Ejecuta la consulta multinivel contra MySQL y actualiza la grilla."""
        try:
            rol_id = self.cbo_rol.currentData()
            if rol_id is None:
                rol_id = 0

            turno = self.cbo_turno.currentText()
            solo_activos = self.chk_activos.isChecked()
            criterio = self.txt_buscar.text()

            lista_filtrada = self._controlador_emp.filtrar_reporte(
                rol_id, turno, solo_activos, criterio
            )
            self._renderizar_tabla(lista_filtrada)
            self._actualizar_feedback_ux(len(lista_filtrada))

        except BibliotecaException as ex:
            self.lbl_contador.setText(f"Error al consultar datos: {ex}")

    def _renderizar_tabla(self, lista):
        """Puebla la grilla aplicando ordenamiento seguro y semáforo visual UX."""
        # IMPORTANTE: Desactivar ordenamiento antes de insertar filas para evitar desalineación
        self.tbl_reporte.setSortingEnabled(False)
        self.tbl_reporte.setRowCount(0)

        for fila_idx, emp in enumerate(lista):
            self.tbl_reporte.insertRow(fila_idx)

            # Guardamos el ID oculto en la celda 0 para consultas dinámicas al seleccionar
            item_cod = QTableWidgetItem(emp['codigo_empleado'])
            item_cod.setData(99, emp['id_usuario'])
            item_cod.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            item_dni = QTableWidgetItem(emp['numero_documento'])
            item_dni.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            item_nom = QTableWidgetItem(emp['nombre_completo'])
            item_cargo = QTableWidgetItem(emp['cargo'])

            item_turno = QTableWidgetItem(emp['turno'])
            item_turno.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            item_rol = QTableWidgetItem(emp['rol'])
            item_rol.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            item_estado = QTableWidgetItem(emp['estado'])
            item_estado.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            es_inactivo = (emp['estado'] == 'Inactivo')
            celdas = (item_cod, item_dni, item_nom, item_cargo, item_turno, item_rol, item_estado)

            for col_idx, item in enumerate(celdas):
                # UX Defensiva: celdas de solo lectura
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)

                # Semáforo Visual UX
                if es_inactivo:
                    item.setForeground(QBrush(QColor(140, 140, 140)))
                    fuente = item.font()
                    fuente.setItalic(True)
                    item.setFont(fuente)
                elif col_idx == 6:
                    item.setForeground(QBrush(QColor(0, 128, 0)))

                self.tbl_reporte.setItem(fila_idx, col_idx, item)

        # Reactivamos el ordenamiento interactivo por clic en cabeceras
        self.tbl_reporte.setSortingEnabled(True)

    def _actualizar_feedback_ux(self, total: int):
        """Informa al usuario el resultado de su consulta de manera clara."""
        if total == 0:
            self.lbl_contador.setText("No se encontraron colaboradores con los filtros aplicados.")
            self.lbl_detalle_empleado.setText("Sin selección activa.")
        elif total == 1:
            self.lbl_contador.setText("Mostrando 1 colaborador encontrado.")
        else:
            self.lbl_contador.setText(f"Mostrando {total} colaboradores encontrados.")

    def _al_seleccionar_fila(self):
        """
        Conexión dinámica tabla -> base de datos:
        Al seleccionar una fila, consulta los datos completos del colaborador por su ID.
        """
        fila = self.tbl_reporte.currentRow()
        if fila < 0:
            return

        item_codigo = self.tbl_reporte.item(fila, 0)
        if not item_codigo:
            return

        id_usuario = item_codigo.data(99)
        try:
            datos = self._controlador_emp.obtener_empleado_por_id(id_usuario)
            self.lbl_detalle_empleado.setText(
                f"Colaborador: {datos['apellidos']}, {datos['nombres']}   |   "
                f"Usuario de Acceso: {datos['username']}   |   "
                f"Cargo: {datos['cargo']} ({datos['turno']})"
            )
        except BibliotecaException as error:
            self.lbl_detalle_empleado.setText(f"No se pudo cargar el detalle: {error}")
    
    def _exportar_a_excel(self):

        """Exporta los registros visibles/filtrados de la grilla a un archivo CSV para Excel."""
        total_filas = self.tbl_reporte.rowCount()
        if total_filas == 0:
            QMessageBox.warning(self, "Sin Datos", "No hay registros filtrados en la tabla para exportar.")
            return
        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar Reporte en Excel (CSV)",
            "Reporte_Filtrado.csv",
            "Archivo CSV para Excel (*.csv)"
        )
        if not ruta:
            return
        try:
            total_cols = self.tbl_reporte.columnCount()
            cabeceras = [self.tbl_reporte.horizontalHeaderItem(c).text() for c in range(total_cols)]
            with open(ruta, mode="w", newline="", encoding="utf-8-sig") as archivo:
                escritor = csv.writer(archivo, delimiter=";")
                escritor.writerow(cabeceras)
                for fila in range(total_filas):
                    datos_fila = [
                        self.tbl_reporte.item(fila, col).text() if self.tbl_reporte.item(fila, col) else ""
                        for col in range(total_cols)
                    ]
                    escritor.writerow(datos_fila)
            QMessageBox.information(self, "Exportación Exitosa", f"Se exportaron {total_filas} registros correctamente.")
        except PermissionError:
            QMessageBox.critical(self, "Archivo Abierto", "Cierre el archivo en Excel antes de volver a exportarlo.")
        except Exception as error:
            QMessageBox.critical(self, "Error", f"No se pudo exportar el archivo: {error}")