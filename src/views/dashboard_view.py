from PySide6.QtWidgets import QWidget, QVBoxLayout, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCharts import (
    QChart, QChartView, QPieSeries,
    QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
)
from views.ui.frm_dashboard_ui import Ui_Form
from controllers.empleado_controller import EmpleadoController
from controllers.rol_controller import RolController
from exceptions.biblioteca_exceptions import BibliotecaException
from views.empleado_form_dialog import EmpleadoFormDialog


class DashboardView(QWidget, Ui_Form):
    """Tablero Gerencial con KPIs, Gráficos Dinámicos (QtCharts) e Integración TX."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador_emp = EmpleadoController()
        self._controlador_rol = RolController()

        self._vista_pastel = self._crear_visor_grafico(self.frame_grafico_estado)
        self._vista_barras = self._crear_visor_grafico(self.frame_grafico_turnos)

        self._cargar_combo_roles()

        self.cbo_rol.currentIndexChanged.connect(self._actualizar_tablero)
        self.cbo_turno.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_activos.stateChanged.connect(self._actualizar_tablero)
        self.btn_nuevo_tx.clicked.connect(self._abrir_registro_transaccional)

        self._actualizar_tablero()

    def _crear_visor_grafico(self, contenedor_frame) -> QChartView:
        if contenedor_frame.layout() is None:
            layout = QVBoxLayout(contenedor_frame)
            layout.setContentsMargins(4, 4, 4, 4)

        visor = QChartView()
        visor.setRenderHint(QPainter.RenderHint.Antialiasing)
        contenedor_frame.layout().addWidget(visor)
        return visor

    def _cargar_combo_roles(self):
        try:
            self.cbo_rol.blockSignals(True)
            rol_previo = self.cbo_rol.currentData()

            roles = self._controlador_rol.obtener_roles()
            self.cbo_rol.clear()
            self.cbo_rol.addItem("-- Todos los Roles --", 0)
            for r in roles:
                self.cbo_rol.addItem(r.nombre_rol, r.id_rol)

            if rol_previo is not None:
                indice = self.cbo_rol.findData(rol_previo)
                if indice >= 0:
                    self.cbo_rol.setCurrentIndex(indice)

            self.cbo_rol.blockSignals(False)
        except BibliotecaException as error:
            QMessageBox.critical(self, "Error de Sincronización", f"No se pudo cargar roles: {error}")

    def _actualizar_tablero(self):
        try:
            rol_id = self.cbo_rol.currentData()
            if rol_id is None:
                rol_id = 0

            turno = self.cbo_turno.currentText()
            solo_activos = self.chk_activos.isChecked()

            datos = self._controlador_emp.obtener_estadisticas_dashboard(
                rol_id, turno, solo_activos
            )

            total = int(datos.get("total_personal", 0))
            activos = int(datos.get("total_activos", 0))
            inactivos = int(datos.get("total_inactivos", 0))
            manana = int(datos.get("turno_manana", 0))
            tarde = int(datos.get("turno_tarde", 0))
            noche = int(datos.get("turno_noche", 0))
            completo = int(datos.get("turno_completo", 0))

            self.lbl_kpi_total.setText(str(total))
            self.lbl_kpi_activos.setText(str(activos))
            self.lbl_kpi_inactivos.setText(str(inactivos))

            self._dibujar_grafico_pastel(activos, inactivos, total)
            self._dibujar_grafico_barras(manana, tarde, noche, completo)
        except BibliotecaException as error:
            QMessageBox.critical(self, "Error en Tablero", str(error))

    def _dibujar_grafico_pastel(self, activos: int, inactivos: int, total: int):
        serie = QPieSeries()
        divisor = total if total > 0 else 1
        pct_act = round((activos / divisor) * 100, 1)
        pct_ina = round((inactivos / divisor) * 100, 1)

        if activos > 0:
            porcion_act = serie.append(f"Activos: {activos} ({pct_act}%)", activos)
            porcion_act.setBrush(QColor("#2E7D32"))
            porcion_act.setLabelVisible(True)

        if inactivos > 0:
            porcion_ina = serie.append(f"Inactivos: {inactivos} ({pct_ina}%)", inactivos)
            porcion_ina.setBrush(QColor("#9E9E9E"))
            porcion_ina.setLabelVisible(True)

        if total == 0:
            porcion_vacia = serie.append("Sin datos (0%)", 1)
            porcion_vacia.setBrush(QColor("#E0E0E0"))
            porcion_vacia.setLabelVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Disponibilidad del Personal (%)")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_pastel.setChart(grafico)

    def _dibujar_grafico_barras(self, manana: int, tarde: int, noche: int, completo: int):
        conjunto = QBarSet("Colaboradores")
        conjunto.setColor(QColor("#1565C0"))
        conjunto.append([manana, tarde, noche, completo])

        serie = QBarSeries()
        serie.append(conjunto)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Distribución de Personal por Turno")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        eje_x = QBarCategoryAxis()
        eje_x.append(["Mañana", "Tarde", "Noche", "Completo"])
        grafico.addAxis(eje_x, Qt.AlignmentFlag.AlignBottom)
        serie.attachAxis(eje_x)

        maximo = max(manana, tarde, noche, completo, 1)
        eje_y = QValueAxis()
        eje_y.setLabelFormat("%d")
        eje_y.setRange(0, maximo + 1)
        grafico.addAxis(eje_y, Qt.AlignmentFlag.AlignLeft)
        serie.attachAxis(eje_y)

        grafico.legend().setVisible(False)
        self._vista_barras.setChart(grafico)

    def _abrir_registro_transaccional(self):
        dialogo = EmpleadoFormDialog(self)
        dialogo.exec()
        self._cargar_combo_roles()
        self._actualizar_tablero()
