# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_dashboard.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGroupBox, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(960, 580)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.hl_header = QHBoxLayout()
        self.hl_header.setObjectName(u"hl_header")
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_titulo.setFont(font)

        self.hl_header.addWidget(self.lbl_titulo)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.hl_header.addItem(self.horizontalSpacer)

        self.btn_nuevo_tx = QPushButton(Form)
        self.btn_nuevo_tx.setObjectName(u"btn_nuevo_tx")

        self.hl_header.addWidget(self.btn_nuevo_tx)


        self.verticalLayout.addLayout(self.hl_header)

        self.grp_filtros = QGroupBox(Form)
        self.grp_filtros.setObjectName(u"grp_filtros")
        self.hl_filtros = QHBoxLayout(self.grp_filtros)
        self.hl_filtros.setObjectName(u"hl_filtros")
        self.l1 = QLabel(self.grp_filtros)
        self.l1.setObjectName(u"l1")

        self.hl_filtros.addWidget(self.l1)

        self.cbo_rol = QComboBox(self.grp_filtros)
        self.cbo_rol.setObjectName(u"cbo_rol")

        self.hl_filtros.addWidget(self.cbo_rol)

        self.l2 = QLabel(self.grp_filtros)
        self.l2.setObjectName(u"l2")

        self.hl_filtros.addWidget(self.l2)

        self.cbo_turno = QComboBox(self.grp_filtros)
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.setObjectName(u"cbo_turno")

        self.hl_filtros.addWidget(self.cbo_turno)

        self.chk_activos = QCheckBox(self.grp_filtros)
        self.chk_activos.setObjectName(u"chk_activos")

        self.hl_filtros.addWidget(self.chk_activos)


        self.verticalLayout.addWidget(self.grp_filtros)

        self.hl_kpis = QHBoxLayout()
        self.hl_kpis.setObjectName(u"hl_kpis")
        self.card_total = QFrame(Form)
        self.card_total.setObjectName(u"card_total")
        self.card_total.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_k1 = QVBoxLayout(self.card_total)
        self.vl_k1.setObjectName(u"vl_k1")
        self.lt1 = QLabel(self.card_total)
        self.lt1.setObjectName(u"lt1")
        self.lt1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k1.addWidget(self.lt1)

        self.lbl_kpi_total = QLabel(self.card_total)
        self.lbl_kpi_total.setObjectName(u"lbl_kpi_total")
        font1 = QFont()
        font1.setPointSize(22)
        font1.setBold(True)
        self.lbl_kpi_total.setFont(font1)
        self.lbl_kpi_total.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k1.addWidget(self.lbl_kpi_total)


        self.hl_kpis.addWidget(self.card_total)

        self.card_activos = QFrame(Form)
        self.card_activos.setObjectName(u"card_activos")
        self.card_activos.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_k2 = QVBoxLayout(self.card_activos)
        self.vl_k2.setObjectName(u"vl_k2")
        self.lt2 = QLabel(self.card_activos)
        self.lt2.setObjectName(u"lt2")
        self.lt2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k2.addWidget(self.lt2)

        self.lbl_kpi_activos = QLabel(self.card_activos)
        self.lbl_kpi_activos.setObjectName(u"lbl_kpi_activos")
        self.lbl_kpi_activos.setFont(font1)
        self.lbl_kpi_activos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k2.addWidget(self.lbl_kpi_activos)


        self.hl_kpis.addWidget(self.card_activos)

        self.card_inactivos = QFrame(Form)
        self.card_inactivos.setObjectName(u"card_inactivos")
        self.card_inactivos.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_k3 = QVBoxLayout(self.card_inactivos)
        self.vl_k3.setObjectName(u"vl_k3")
        self.lt3 = QLabel(self.card_inactivos)
        self.lt3.setObjectName(u"lt3")
        self.lt3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k3.addWidget(self.lt3)

        self.lbl_kpi_inactivos = QLabel(self.card_inactivos)
        self.lbl_kpi_inactivos.setObjectName(u"lbl_kpi_inactivos")
        self.lbl_kpi_inactivos.setFont(font1)
        self.lbl_kpi_inactivos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_k3.addWidget(self.lbl_kpi_inactivos)


        self.hl_kpis.addWidget(self.card_inactivos)


        self.verticalLayout.addLayout(self.hl_kpis)

        self.hl_graficos = QHBoxLayout()
        self.hl_graficos.setObjectName(u"hl_graficos")
        self.frame_grafico_estado = QFrame(Form)
        self.frame_grafico_estado.setObjectName(u"frame_grafico_estado")
        self.frame_grafico_estado.setFrameShape(QFrame.Shape.StyledPanel)

        self.hl_graficos.addWidget(self.frame_grafico_estado)

        self.frame_grafico_turnos = QFrame(Form)
        self.frame_grafico_turnos.setObjectName(u"frame_grafico_turnos")
        self.frame_grafico_turnos.setFrameShape(QFrame.Shape.StyledPanel)

        self.hl_graficos.addWidget(self.frame_grafico_turnos)


        self.verticalLayout.addLayout(self.hl_graficos)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Tablero Gerencial de Personal", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"Tablero Gerencial y Estad\u00edsticas de Personal", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("Form", u"+ Registrar Colaborador (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.l1.setText(QCoreApplication.translate("Form", u"Rol:", None))
        self.l2.setText(QCoreApplication.translate("Form", u"Turno:", None))
        self.cbo_turno.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_turno.setItemText(1, QCoreApplication.translate("Form", u"Ma\u00f1ana", None))
        self.cbo_turno.setItemText(2, QCoreApplication.translate("Form", u"Tarde", None))
        self.cbo_turno.setItemText(3, QCoreApplication.translate("Form", u"Noche", None))
        self.cbo_turno.setItemText(4, QCoreApplication.translate("Form", u"Completo", None))

        self.chk_activos.setText(QCoreApplication.translate("Form", u"Mostrar solo personal activo", None))
        self.lt1.setText(QCoreApplication.translate("Form", u"TOTAL PERSONAL", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("Form", u"0", None))
        self.lt2.setText(QCoreApplication.translate("Form", u"PERSONAL ACTIVO", None))
        self.lbl_kpi_activos.setStyleSheet(QCoreApplication.translate("Form", u"color: #2E7D32;", None))
        self.lbl_kpi_activos.setText(QCoreApplication.translate("Form", u"0", None))
        self.lt3.setText(QCoreApplication.translate("Form", u"PERSONAL INACTIVO", None))
        self.lbl_kpi_inactivos.setStyleSheet(QCoreApplication.translate("Form", u"color: #757575;", None))
        self.lbl_kpi_inactivos.setText(QCoreApplication.translate("Form", u"0", None))
    # retranslateUi

