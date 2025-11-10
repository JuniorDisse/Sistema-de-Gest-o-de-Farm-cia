# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tela.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QRadioButton, QSizePolicy,
    QSpacerItem, QSpinBox, QStackedWidget, QTabWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)
import resourcefiles_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1067, 679)
        MainWindow.setMinimumSize(QSize(800, 600))
        MainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: #f5f5f5;\n"
"    font-family: 'Segoe UI', Arial, sans-serif;\n"
"}\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    padding: 12px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1976D2;\n"
"}\n"
"\n"
"QLineEdit, QSpinBox, QComboBox {\n"
"    border: 2px solid #e0e0e0;\n"
"    border-radius: 6px;\n"
"    padding: 8px 12px;\n"
"    font-size: 14px;\n"
"    background-color: white;\n"
"}\n"
"\n"
"QLineEdit:focus, QSpinBox:focus, QComboBox:focus {\n"
"    border-color: #2196F3;\n"
"}\n"
"\n"
"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #e0e0e0;\n"
"    border-radius: 8px;\n"
"    alternate-background-color: #f8f9fa;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #2196F3;\n"
"    color: white;\n"
"    padding: 10px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QTabWidget::pane {\n"
"    border: 1px solid #e0e0e0;\n"
"    border-radius: 8px"
                        ";\n"
"    background-color: white;\n"
"}\n"
"\n"
"QTabBar::tab {\n"
"    background-color: #f0f0f0;\n"
"    padding: 10px 20px;\n"
"    border-top-left-radius: 8px;\n"
"    border-top-right-radius: 8px;\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"    background-color: #2196F3;\n"
"    color: white;\n"
"}\n"
"\n"
"QFrame {\n"
"    border-radius: 8px;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setStyleSheet(u"background-color: #e3f2fd;")
        self.gridLayout_2 = QGridLayout(self.widget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.stackedWidget = QStackedWidget(self.widget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.pageMain = QWidget()
        self.pageMain.setObjectName(u"pageMain")
        self.gridLayout_4 = QGridLayout(self.pageMain)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.widget_2 = QWidget(self.pageMain)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"background-color: #e3f2fd;")
        self.gridLayout_3 = QGridLayout(self.widget_2)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_welcome = QLabel(self.widget_2)
        self.label_welcome.setObjectName(u"label_welcome")
        self.label_welcome.setStyleSheet(u"font-size: 24px;\n"
"font-weight: bold;\n"
"color: #1976d2;\n"
"padding: 20px;")
        self.label_welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_welcome)

        self.frame_stats = QFrame(self.widget_2)
        self.frame_stats.setObjectName(u"frame_stats")
        self.frame_stats.setStyleSheet(u"background-color: white;\n"
"border-radius: 12px;\n"
"padding: 20px;\n"
"border: 1px solid #e0e0e0;")
        self.frame_stats.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_stats.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_stats)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.frame_stat1 = QFrame(self.frame_stats)
        self.frame_stat1.setObjectName(u"frame_stat1")
        self.frame_stat1.setStyleSheet(u"background-color: #e8f5e8;\n"
"border-left: 4px solid #4caf50;\n"
"padding: 15px;\n"
"border-radius: 8px;")
        self.frame_stat1.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_stat1.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_stat1)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_stat1_title = QLabel(self.frame_stat1)
        self.label_stat1_title.setObjectName(u"label_stat1_title")
        self.label_stat1_title.setStyleSheet(u"color: #546e7a;\n"
"font-size: 12px;\n"
"font-weight: bold;")

        self.verticalLayout_5.addWidget(self.label_stat1_title)

        self.label_stat1_value = QLabel(self.frame_stat1)
        self.label_stat1_value.setObjectName(u"label_stat1_value")
        self.label_stat1_value.setStyleSheet(u"font-size: 28px;\n"
"font-weight: bold;\n"
"color: #4caf50;")

        self.verticalLayout_5.addWidget(self.label_stat1_value)


        self.horizontalLayout_3.addWidget(self.frame_stat1)

        self.frame_stat2 = QFrame(self.frame_stats)
        self.frame_stat2.setObjectName(u"frame_stat2")
        self.frame_stat2.setStyleSheet(u"background-color: #ffebee;\n"
"border-left: 4px solid #f44336;\n"
"padding: 15px;\n"
"border-radius: 8px;")
        self.frame_stat2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_stat2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_stat2)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_stat2_title = QLabel(self.frame_stat2)
        self.label_stat2_title.setObjectName(u"label_stat2_title")
        self.label_stat2_title.setStyleSheet(u"color: #546e7a;\n"
"font-size: 12px;\n"
"font-weight: bold;")

        self.verticalLayout_6.addWidget(self.label_stat2_title)

        self.label_stat2_value = QLabel(self.frame_stat2)
        self.label_stat2_value.setObjectName(u"label_stat2_value")
        self.label_stat2_value.setStyleSheet(u"font-size: 28px;\n"
"font-weight: bold;\n"
"color: #f44336;")

        self.verticalLayout_6.addWidget(self.label_stat2_value)


        self.horizontalLayout_3.addWidget(self.frame_stat2)

        self.frame_stat3 = QFrame(self.frame_stats)
        self.frame_stat3.setObjectName(u"frame_stat3")
        self.frame_stat3.setStyleSheet(u"background-color: #e3f2fd;\n"
"border-left: 4px solid #2196f3;\n"
"padding: 15px;\n"
"border-radius: 8px;")
        self.frame_stat3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_stat3.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.frame_stat3)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.label_stat3_title = QLabel(self.frame_stat3)
        self.label_stat3_title.setObjectName(u"label_stat3_title")
        self.label_stat3_title.setStyleSheet(u"color: #546e7a;\n"
"font-size: 12px;\n"
"font-weight: bold;")

        self.verticalLayout_16.addWidget(self.label_stat3_title)

        self.label_stat3_value = QLabel(self.frame_stat3)
        self.label_stat3_value.setObjectName(u"label_stat3_value")
        self.label_stat3_value.setStyleSheet(u"font-size: 28px;\n"
"font-weight: bold;\n"
"color: #2196f3;")

        self.verticalLayout_16.addWidget(self.label_stat3_value)


        self.horizontalLayout_3.addWidget(self.frame_stat3)


        self.verticalLayout_2.addWidget(self.frame_stats)

        self.line_2 = QFrame(self.widget_2)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_2)


        self.gridLayout_3.addLayout(self.verticalLayout_2, 0, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.btnVendas_2 = QPushButton(self.widget_2)
        self.btnVendas_2.setObjectName(u"btnVendas_2")
        self.btnVendas_2.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-size: 16px;")
        icon = QIcon()
        icon.addFile(u":/imagens/vendas (1).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnVendas_2.setIcon(icon)
        self.btnVendas_2.setIconSize(QSize(90, 90))

        self.horizontalLayout_2.addWidget(self.btnVendas_2)

        self.btnUsuario_2 = QPushButton(self.widget_2)
        self.btnUsuario_2.setObjectName(u"btnUsuario_2")
        self.btnUsuario_2.setStyleSheet(u"background-color: #2196f3;\n"
"color: white;\n"
"font-size: 16px;")
        icon1 = QIcon()
        icon1.addFile(u":/imagens/novo-usuario.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnUsuario_2.setIcon(icon1)
        self.btnUsuario_2.setIconSize(QSize(90, 90))

        self.horizontalLayout_2.addWidget(self.btnUsuario_2)

        self.btnEstoque_2 = QPushButton(self.widget_2)
        self.btnEstoque_2.setObjectName(u"btnEstoque_2")
        self.btnEstoque_2.setStyleSheet(u"background-color: #ff9800;\n"
"color: white;\n"
"font-size: 16px;")
        icon2 = QIcon()
        icon2.addFile(u":/imagens/grafico.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnEstoque_2.setIcon(icon2)
        self.btnEstoque_2.setIconSize(QSize(90, 90))

        self.horizontalLayout_2.addWidget(self.btnEstoque_2)

        self.btnRelatorio_2 = QPushButton(self.widget_2)
        self.btnRelatorio_2.setObjectName(u"btnRelatorio_2")
        self.btnRelatorio_2.setStyleSheet(u"background-color: #9c27b0;\n"
"color: white;\n"
"font-size: 16px;")
        icon3 = QIcon()
        icon3.addFile(u":/imagens/gestao-de-produtos.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnRelatorio_2.setIcon(icon3)
        self.btnRelatorio_2.setIconSize(QSize(90, 90))

        self.horizontalLayout_2.addWidget(self.btnRelatorio_2)


        self.gridLayout_3.addLayout(self.horizontalLayout_2, 1, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.btnVendas = QPushButton(self.widget_2)
        self.btnVendas.setObjectName(u"btnVendas")
        self.btnVendas.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-size: 14px;")

        self.verticalLayout_3.addWidget(self.btnVendas)

        self.btnUsuario = QPushButton(self.widget_2)
        self.btnUsuario.setObjectName(u"btnUsuario")
        self.btnUsuario.setStyleSheet(u"background-color: #2196f3;\n"
"color: white;\n"
"font-size: 14px;")

        self.verticalLayout_3.addWidget(self.btnUsuario)


        self.horizontalLayout.addLayout(self.verticalLayout_3)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.btnEstoque = QPushButton(self.widget_2)
        self.btnEstoque.setObjectName(u"btnEstoque")
        self.btnEstoque.setStyleSheet(u"background-color: #ff9800;\n"
"color: white;\n"
"font-size: 14px;")

        self.verticalLayout_4.addWidget(self.btnEstoque)

        self.btnRelatorio = QPushButton(self.widget_2)
        self.btnRelatorio.setObjectName(u"btnRelatorio")
        self.btnRelatorio.setStyleSheet(u"background-color: #9c27b0;\n"
"color: white;\n"
"font-size: 14px;")

        self.verticalLayout_4.addWidget(self.btnRelatorio)


        self.horizontalLayout.addLayout(self.verticalLayout_4)


        self.gridLayout_3.addLayout(self.horizontalLayout, 2, 0, 1, 1)


        self.gridLayout_4.addWidget(self.widget_2, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.pageMain)
        self.pageUser = QWidget()
        self.pageUser.setObjectName(u"pageUser")
        self.gridLayout_7 = QGridLayout(self.pageUser)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.btnVoltar = QPushButton(self.pageUser)
        self.btnVoltar.setObjectName(u"btnVoltar")
        self.btnVoltar.setStyleSheet(u"background-color: #757575;\n"
"color: white;")

        self.horizontalLayout_12.addWidget(self.btnVoltar)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_3)

        self.label_10 = QLabel(self.pageUser)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font-size: 24px;\n"
"font-weight: bold;\n"
"color: #1976d2;")

        self.horizontalLayout_12.addWidget(self.label_10)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_4)


        self.gridLayout_7.addLayout(self.horizontalLayout_12, 0, 0, 1, 1)

        self.tabWidget = QTabWidget(self.pageUser)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.gridLayout_6 = QGridLayout(self.tab)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_11 = QLabel(self.tab)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_12.addWidget(self.label_11)

        self.label_12 = QLabel(self.tab)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_12.addWidget(self.label_12)

        self.label_13 = QLabel(self.tab)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_12.addWidget(self.label_13)


        self.horizontalLayout_13.addLayout(self.verticalLayout_12)

        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.lineEdit_nome = QLineEdit(self.tab)
        self.lineEdit_nome.setObjectName(u"lineEdit_nome")

        self.verticalLayout_11.addWidget(self.lineEdit_nome)

        self.comboFuncao = QComboBox(self.tab)
        self.comboFuncao.addItem("")
        self.comboFuncao.addItem("")
        self.comboFuncao.addItem("")
        self.comboFuncao.addItem("")
        self.comboFuncao.setObjectName(u"comboFuncao")

        self.verticalLayout_11.addWidget(self.comboFuncao)

        self.lineEdit_senha = QLineEdit(self.tab)
        self.lineEdit_senha.setObjectName(u"lineEdit_senha")
        self.lineEdit_senha.setEchoMode(QLineEdit.EchoMode.Password)

        self.verticalLayout_11.addWidget(self.lineEdit_senha)


        self.horizontalLayout_13.addLayout(self.verticalLayout_11)


        self.gridLayout_6.addLayout(self.horizontalLayout_13, 0, 0, 1, 1)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_5)

        self.btnCadastrarUsuario = QPushButton(self.tab)
        self.btnCadastrarUsuario.setObjectName(u"btnCadastrarUsuario")
        self.btnCadastrarUsuario.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_14.addWidget(self.btnCadastrarUsuario)


        self.gridLayout_6.addLayout(self.horizontalLayout_14, 1, 0, 1, 1)

        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.gridLayout_8 = QGridLayout(self.tab_2)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_15 = QLabel(self.tab_2)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_13.addWidget(self.label_15)

        self.label_17 = QLabel(self.tab_2)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_13.addWidget(self.label_17)

        self.label_18 = QLabel(self.tab_2)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout_13.addWidget(self.label_18)


        self.horizontalLayout_15.addLayout(self.verticalLayout_13)

        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.lineEdit_id = QLineEdit(self.tab_2)
        self.lineEdit_id.setObjectName(u"lineEdit_id")

        self.verticalLayout_14.addWidget(self.lineEdit_id)

        self.lineEdit_nome_edit = QLineEdit(self.tab_2)
        self.lineEdit_nome_edit.setObjectName(u"lineEdit_nome_edit")

        self.verticalLayout_14.addWidget(self.lineEdit_nome_edit)

        self.comboFuncaoEdit = QComboBox(self.tab_2)
        self.comboFuncaoEdit.addItem("")
        self.comboFuncaoEdit.addItem("")
        self.comboFuncaoEdit.addItem("")
        self.comboFuncaoEdit.setObjectName(u"comboFuncaoEdit")

        self.verticalLayout_14.addWidget(self.comboFuncaoEdit)


        self.horizontalLayout_15.addLayout(self.verticalLayout_14)


        self.gridLayout_8.addLayout(self.horizontalLayout_15, 0, 0, 1, 1)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_16.addItem(self.horizontalSpacer_6)

        self.btnAtt = QPushButton(self.tab_2)
        self.btnAtt.setObjectName(u"btnAtt")
        self.btnAtt.setStyleSheet(u"background-color: #2196f3;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_16.addWidget(self.btnAtt)


        self.gridLayout_8.addLayout(self.horizontalLayout_16, 1, 0, 1, 1)

        self.tabWidget.addTab(self.tab_2, "")

        self.gridLayout_7.addWidget(self.tabWidget, 1, 0, 1, 1)

        self.tblUser = QTableWidget(self.pageUser)
        if (self.tblUser.columnCount() < 5):
            self.tblUser.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblUser.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblUser.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblUser.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblUser.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblUser.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblUser.setObjectName(u"tblUser")

        self.gridLayout_7.addWidget(self.tblUser, 2, 0, 1, 1)

        self.stackedWidget.addWidget(self.pageUser)
        self.pageEstoque = QWidget()
        self.pageEstoque.setObjectName(u"pageEstoque")
        self.gridLayout_9 = QGridLayout(self.pageEstoque)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.btnVoltar_2 = QPushButton(self.pageEstoque)
        self.btnVoltar_2.setObjectName(u"btnVoltar_2")
        self.btnVoltar_2.setStyleSheet(u"background-color: #757575;\n"
"color: white;")

        self.horizontalLayout_17.addWidget(self.btnVoltar_2)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_7)

        self.label_21 = QLabel(self.pageEstoque)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setStyleSheet(u"font-size: 24px;\n"
"font-weight: bold;\n"
"color: #1976d2;")

        self.horizontalLayout_17.addWidget(self.label_21)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_8)


        self.verticalLayout_15.addLayout(self.horizontalLayout_17)

        self.lineEdit_pesquisa = QLineEdit(self.pageEstoque)
        self.lineEdit_pesquisa.setObjectName(u"lineEdit_pesquisa")

        self.verticalLayout_15.addWidget(self.lineEdit_pesquisa)

        self.tableWidget_estoque = QTableWidget(self.pageEstoque)
        if (self.tableWidget_estoque.columnCount() < 8):
            self.tableWidget_estoque.setColumnCount(8)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(2, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(3, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(4, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(5, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(6, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tableWidget_estoque.setHorizontalHeaderItem(7, __qtablewidgetitem12)
        self.tableWidget_estoque.setObjectName(u"tableWidget_estoque")

        self.verticalLayout_15.addWidget(self.tableWidget_estoque)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.btnNovoProduto = QPushButton(self.pageEstoque)
        self.btnNovoProduto.setObjectName(u"btnNovoProduto")
        self.btnNovoProduto.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_18.addWidget(self.btnNovoProduto)

        self.btnAjustarEstoque = QPushButton(self.pageEstoque)
        self.btnAjustarEstoque.setObjectName(u"btnAjustarEstoque")
        self.btnAjustarEstoque.setStyleSheet(u"background-color: #ff9800;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_18.addWidget(self.btnAjustarEstoque)

        self.btnImprimirRelatorio = QPushButton(self.pageEstoque)
        self.btnImprimirRelatorio.setObjectName(u"btnImprimirRelatorio")
        self.btnImprimirRelatorio.setStyleSheet(u"background-color: #2196f3;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_18.addWidget(self.btnImprimirRelatorio)

        self.btnExportarDados = QPushButton(self.pageEstoque)
        self.btnExportarDados.setObjectName(u"btnExportarDados")
        self.btnExportarDados.setStyleSheet(u"background-color: #9c27b0;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_18.addWidget(self.btnExportarDados)


        self.verticalLayout_15.addLayout(self.horizontalLayout_18)


        self.gridLayout_9.addLayout(self.verticalLayout_15, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.pageEstoque)
        self.pageVendas = QWidget()
        self.pageVendas.setObjectName(u"pageVendas")
        self.gridLayout_5 = QGridLayout(self.pageVendas)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.btnVoltarVendas = QPushButton(self.pageVendas)
        self.btnVoltarVendas.setObjectName(u"btnVoltarVendas")
        self.btnVoltarVendas.setStyleSheet(u"background-color: #757575;\n"
"color: white;")

        self.horizontalLayout_6.addWidget(self.btnVoltarVendas)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_2)

        self.label_6 = QLabel(self.pageVendas)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"font-size: 24px;\n"
"font-weight: bold;\n"
"color: #1976d2;")

        self.horizontalLayout_6.addWidget(self.label_6)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer)

        self.label_venda_id = QLabel(self.pageVendas)
        self.label_venda_id.setObjectName(u"label_venda_id")
        self.label_venda_id.setStyleSheet(u"font-weight: bold;\n"
"color: #666;\n"
"background-color: #f0f0f0;\n"
"padding: 5px 10px;\n"
"border-radius: 4px;")

        self.horizontalLayout_6.addWidget(self.label_venda_id)


        self.gridLayout_5.addLayout(self.horizontalLayout_6, 0, 0, 1, 2)

        self.frame_produto = QFrame(self.pageVendas)
        self.frame_produto.setObjectName(u"frame_produto")
        self.frame_produto.setStyleSheet(u"background-color: white;\n"
"border-radius: 8px;\n"
"padding: 15px;\n"
"border: 1px solid #e0e0e0;")
        self.frame_produto.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_produto.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame_produto)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.frame_produto)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout.addWidget(self.label)

        self.label_2 = QLabel(self.frame_produto)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.verticalLayout.addWidget(self.label_2)


        self.horizontalLayout_11.addLayout(self.verticalLayout)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.lineCod = QLineEdit(self.frame_produto)
        self.lineCod.setObjectName(u"lineCod")

        self.horizontalLayout_4.addWidget(self.lineCod)

        self.btnPesquisarProduto = QPushButton(self.frame_produto)
        self.btnPesquisarProduto.setObjectName(u"btnPesquisarProduto")
        self.btnPesquisarProduto.setStyleSheet(u"background-color: #2196f3;\n"
"color: white;\n"
"font-weight: bold;")

        self.horizontalLayout_4.addWidget(self.btnPesquisarProduto)


        self.verticalLayout_9.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.lineNomeVenda = QLineEdit(self.frame_produto)
        self.lineNomeVenda.setObjectName(u"lineNomeVenda")
        self.lineNomeVenda.setReadOnly(True)

        self.horizontalLayout_5.addWidget(self.lineNomeVenda)

        self.label_3 = QLabel(self.frame_produto)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.horizontalLayout_5.addWidget(self.label_3)

        self.spinQuant = QSpinBox(self.frame_produto)
        self.spinQuant.setObjectName(u"spinQuant")
        self.spinQuant.setMinimum(1)
        self.spinQuant.setMaximum(999)
        self.spinQuant.setValue(1)

        self.horizontalLayout_5.addWidget(self.spinQuant)

        self.label_4 = QLabel(self.frame_produto)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.horizontalLayout_5.addWidget(self.label_4)

        self.linePrecUni = QLineEdit(self.frame_produto)
        self.linePrecUni.setObjectName(u"linePrecUni")

        self.horizontalLayout_5.addWidget(self.linePrecUni)

        self.label_5 = QLabel(self.frame_produto)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.linePrecTotal = QLineEdit(self.frame_produto)
        self.linePrecTotal.setObjectName(u"linePrecTotal")
        self.linePrecTotal.setReadOnly(True)

        self.horizontalLayout_5.addWidget(self.linePrecTotal)


        self.verticalLayout_9.addLayout(self.horizontalLayout_5)


        self.horizontalLayout_11.addLayout(self.verticalLayout_9)


        self.verticalLayout_10.addLayout(self.horizontalLayout_11)

        self.btnConfirmar = QPushButton(self.frame_produto)
        self.btnConfirmar.setObjectName(u"btnConfirmar")
        self.btnConfirmar.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-weight: bold;\n"
"padding: 12px;")

        self.verticalLayout_10.addWidget(self.btnConfirmar)


        self.gridLayout_5.addWidget(self.frame_produto, 1, 0, 1, 2)

        self.tblVendas = QTableWidget(self.pageVendas)
        if (self.tblVendas.columnCount() < 6):
            self.tblVendas.setColumnCount(6)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(0, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(1, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(2, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(3, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(4, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tblVendas.setHorizontalHeaderItem(5, __qtablewidgetitem18)
        self.tblVendas.setObjectName(u"tblVendas")

        self.gridLayout_5.addWidget(self.tblVendas, 2, 0, 1, 2)

        self.frame_total = QFrame(self.pageVendas)
        self.frame_total.setObjectName(u"frame_total")
        self.frame_total.setStyleSheet(u"background-color: white;\n"
"border-radius: 8px;\n"
"padding: 20px;\n"
"border: 1px solid #e0e0e0;")
        self.frame_total.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_total.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_total)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_7 = QLabel(self.frame_total)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font-weight: bold;\n"
"color: #333;")

        self.horizontalLayout_7.addWidget(self.label_7)

        self.cbDesconto = QComboBox(self.frame_total)
        self.cbDesconto.addItem("")
        self.cbDesconto.addItem("")
        self.cbDesconto.addItem("")
        self.cbDesconto.addItem("")
        self.cbDesconto.setObjectName(u"cbDesconto")

        self.horizontalLayout_7.addWidget(self.cbDesconto)


        self.horizontalLayout_10.addLayout(self.horizontalLayout_7)

        self.rbtnParcelado = QRadioButton(self.frame_total)
        self.rbtnParcelado.setObjectName(u"rbtnParcelado")

        self.horizontalLayout_10.addWidget(self.rbtnParcelado)


        self.verticalLayout_8.addLayout(self.horizontalLayout_10)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_8 = QLabel(self.frame_total)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font-size: 18px;\n"
"font-weight: bold;\n"
"color: #333;")

        self.horizontalLayout_8.addWidget(self.label_8)

        self.label_total = QLabel(self.frame_total)
        self.label_total.setObjectName(u"label_total")
        self.label_total.setStyleSheet(u"font-size: 24px;\n"
"font-weight: bold;\n"
"color: #4caf50;")

        self.horizontalLayout_8.addWidget(self.label_total)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_9)

        self.btnFinalizar = QPushButton(self.frame_total)
        self.btnFinalizar.setObjectName(u"btnFinalizar")
        self.btnFinalizar.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-weight: bold;\n"
"font-size: 16px;\n"
"padding: 15px 25px;")

        self.horizontalLayout_8.addWidget(self.btnFinalizar)


        self.verticalLayout_7.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_10)

        self.btnCancelar = QPushButton(self.frame_total)
        self.btnCancelar.setObjectName(u"btnCancelar")
        self.btnCancelar.setStyleSheet(u"background-color: #f44336;\n"
"color: white;\n"
"font-weight: bold;\n"
"padding: 12px 20px;")

        self.horizontalLayout_9.addWidget(self.btnCancelar)


        self.verticalLayout_7.addLayout(self.horizontalLayout_9)


        self.verticalLayout_8.addLayout(self.verticalLayout_7)


        self.gridLayout_5.addWidget(self.frame_total, 3, 0, 1, 2)

        self.stackedWidget.addWidget(self.pageVendas)

        self.gridLayout_2.addWidget(self.stackedWidget, 0, 0, 1, 1)


        self.gridLayout.addWidget(self.widget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)
        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Sistema de Farm\u00e1cia", None))
        self.label_welcome.setText(QCoreApplication.translate("MainWindow", u"Sistema de Gest\u00e3o Farmac\u00eautica", None))
        self.label_stat1_title.setText(QCoreApplication.translate("MainWindow", u"PRODUTOS EM ESTOQUE", None))
        self.label_stat1_value.setText(QCoreApplication.translate("MainWindow", u"42", None))
        self.label_stat2_title.setText(QCoreApplication.translate("MainWindow", u"ESTOQUE BAIXO", None))
        self.label_stat2_value.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.label_stat3_title.setText(QCoreApplication.translate("MainWindow", u"VENDAS HOJE", None))
        self.label_stat3_value.setText(QCoreApplication.translate("MainWindow", u"4990MZN", None))
#if QT_CONFIG(tooltip)
        self.btnVendas_2.setToolTip(QCoreApplication.translate("MainWindow", u"Abrir m\u00f3dulo de Vendas", None))
#endif // QT_CONFIG(tooltip)
        self.btnVendas_2.setText("")
#if QT_CONFIG(tooltip)
        self.btnUsuario_2.setToolTip(QCoreApplication.translate("MainWindow", u"Gerenciar Usu\u00e1rios", None))
#endif // QT_CONFIG(tooltip)
        self.btnUsuario_2.setText("")
#if QT_CONFIG(tooltip)
        self.btnEstoque_2.setToolTip(QCoreApplication.translate("MainWindow", u"Gerenciar Estoque", None))
#endif // QT_CONFIG(tooltip)
        self.btnEstoque_2.setText("")
#if QT_CONFIG(tooltip)
        self.btnRelatorio_2.setToolTip(QCoreApplication.translate("MainWindow", u"Gerar Relat\u00f3rios", None))
#endif // QT_CONFIG(tooltip)
        self.btnRelatorio_2.setText("")
#if QT_CONFIG(tooltip)
        self.btnVendas.setToolTip(QCoreApplication.translate("MainWindow", u"Iniciar nova venda", None))
#endif // QT_CONFIG(tooltip)
        self.btnVendas.setText(QCoreApplication.translate("MainWindow", u"REALIZAR VENDA", None))
#if QT_CONFIG(tooltip)
        self.btnUsuario.setToolTip(QCoreApplication.translate("MainWindow", u"Cadastrar e editar usu\u00e1rios", None))
#endif // QT_CONFIG(tooltip)
        self.btnUsuario.setText(QCoreApplication.translate("MainWindow", u"GERENCIAR USU\u00c1RIOS", None))
#if QT_CONFIG(tooltip)
        self.btnEstoque.setToolTip(QCoreApplication.translate("MainWindow", u"Controlar invent\u00e1rio de produtos", None))
#endif // QT_CONFIG(tooltip)
        self.btnEstoque.setText(QCoreApplication.translate("MainWindow", u"GERENCIAR ESTOQUE", None))
#if QT_CONFIG(tooltip)
        self.btnRelatorio.setToolTip(QCoreApplication.translate("MainWindow", u"Relat\u00f3rios de vendas e estoque", None))
#endif // QT_CONFIG(tooltip)
        self.btnRelatorio.setText(QCoreApplication.translate("MainWindow", u"GERAR RELAT\u00d3RIOS", None))
#if QT_CONFIG(tooltip)
        self.btnVoltar.setToolTip(QCoreApplication.translate("MainWindow", u"Voltar para a tela principal", None))
#endif // QT_CONFIG(tooltip)
        self.btnVoltar.setText(QCoreApplication.translate("MainWindow", u"Voltar", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Gerenciamento de Usu\u00e1rios", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Nome Completo *", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Fun\u00e7\u00e3o *", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Senha *", None))
        self.lineEdit_nome.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Digite o nome completo", None))
        self.comboFuncao.setItemText(0, QCoreApplication.translate("MainWindow", u"Selecione a fun\u00e7\u00e3o", None))
        self.comboFuncao.setItemText(1, QCoreApplication.translate("MainWindow", u"Farmac\u00eautico", None))
        self.comboFuncao.setItemText(2, QCoreApplication.translate("MainWindow", u"Atendente", None))
        self.comboFuncao.setItemText(3, QCoreApplication.translate("MainWindow", u"Gerente", None))

        self.lineEdit_senha.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Digite a senha", None))
        self.btnCadastrarUsuario.setText(QCoreApplication.translate("MainWindow", u"Cadastrar Usu\u00e1rio", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"Cadastrar Usu\u00e1rio", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"ID do Usu\u00e1rio", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Nome", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Fun\u00e7\u00e3o", None))
        self.lineEdit_id.setPlaceholderText(QCoreApplication.translate("MainWindow", u"ID do usu\u00e1rio a editar", None))
        self.lineEdit_nome_edit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Novo nome", None))
        self.comboFuncaoEdit.setItemText(0, QCoreApplication.translate("MainWindow", u"Farmac\u00eautico", None))
        self.comboFuncaoEdit.setItemText(1, QCoreApplication.translate("MainWindow", u"Atendente", None))
        self.comboFuncaoEdit.setItemText(2, QCoreApplication.translate("MainWindow", u"Gerente", None))

        self.btnAtt.setText(QCoreApplication.translate("MainWindow", u"Atualizar Usu\u00e1rio", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"Editar Usu\u00e1rio", None))
        ___qtablewidgetitem = self.tblUser.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tblUser.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Nome", None));
        ___qtablewidgetitem2 = self.tblUser.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Fun\u00e7\u00e3o", None));
        ___qtablewidgetitem3 = self.tblUser.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Data Cadastro", None));
        ___qtablewidgetitem4 = self.tblUser.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"A\u00e7\u00f5es", None));
        self.btnVoltar_2.setText(QCoreApplication.translate("MainWindow", u"Voltar", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Gerenciamento de Estoque", None))
        self.lineEdit_pesquisa.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Pesquisar medicamento por nome, c\u00f3digo ou fornecedor...", None))
        ___qtablewidgetitem5 = self.tableWidget_estoque.horizontalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None));
        ___qtablewidgetitem6 = self.tableWidget_estoque.horizontalHeaderItem(1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Nome do Produto", None));
        ___qtablewidgetitem7 = self.tableWidget_estoque.horizontalHeaderItem(2)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Fornecedor", None));
        ___qtablewidgetitem8 = self.tableWidget_estoque.horizontalHeaderItem(3)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Pre\u00e7o Compra", None));
        ___qtablewidgetitem9 = self.tableWidget_estoque.horizontalHeaderItem(4)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Pre\u00e7o Venda", None));
        ___qtablewidgetitem10 = self.tableWidget_estoque.horizontalHeaderItem(5)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"Quantidade", None));
        ___qtablewidgetitem11 = self.tableWidget_estoque.horizontalHeaderItem(6)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"Validade", None));
        ___qtablewidgetitem12 = self.tableWidget_estoque.horizontalHeaderItem(7)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"Status", None));
        self.btnNovoProduto.setText(QCoreApplication.translate("MainWindow", u"Novo Produto", None))
        self.btnAjustarEstoque.setText(QCoreApplication.translate("MainWindow", u"Ajustar Estoque", None))
        self.btnImprimirRelatorio.setText(QCoreApplication.translate("MainWindow", u"Imprimir Relat\u00f3rio", None))
        self.btnExportarDados.setText(QCoreApplication.translate("MainWindow", u"Exportar Dados", None))
        self.btnVoltarVendas.setText(QCoreApplication.translate("MainWindow", u"Voltar", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Sistema de Vendas", None))
        self.label_venda_id.setText(QCoreApplication.translate("MainWindow", u"Venda: #001234", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo do Produto *", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Nome do Produto", None))
        self.lineCod.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Digite o c\u00f3digo do produto", None))
#if QT_CONFIG(tooltip)
        self.btnPesquisarProduto.setToolTip(QCoreApplication.translate("MainWindow", u"Buscar produto no estoque", None))
#endif // QT_CONFIG(tooltip)
        self.btnPesquisarProduto.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.lineNomeVenda.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Nome do produto aparecer\u00e1 aqui", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Quantidade", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Pre\u00e7o Unit.", None))
        self.linePrecUni.setPlaceholderText(QCoreApplication.translate("MainWindow", u"0,00", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Total", None))
        self.linePrecTotal.setPlaceholderText(QCoreApplication.translate("MainWindow", u"0,00", None))
        self.btnConfirmar.setText(QCoreApplication.translate("MainWindow", u"Adicionar \u00e0 Venda", None))
        ___qtablewidgetitem13 = self.tblVendas.horizontalHeaderItem(0)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None));
        ___qtablewidgetitem14 = self.tblVendas.horizontalHeaderItem(1)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"Descri\u00e7\u00e3o", None));
        ___qtablewidgetitem15 = self.tblVendas.horizontalHeaderItem(2)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"Quant.", None));
        ___qtablewidgetitem16 = self.tblVendas.horizontalHeaderItem(3)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"Pre\u00e7o Uni.", None));
        ___qtablewidgetitem17 = self.tblVendas.horizontalHeaderItem(4)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"Total", None));
        ___qtablewidgetitem18 = self.tblVendas.horizontalHeaderItem(5)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"A\u00e7\u00f5es", None));
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Desconto (%)", None))
        self.cbDesconto.setItemText(0, QCoreApplication.translate("MainWindow", u"Sem desconto", None))
        self.cbDesconto.setItemText(1, QCoreApplication.translate("MainWindow", u"5%", None))
        self.cbDesconto.setItemText(2, QCoreApplication.translate("MainWindow", u"10%", None))
        self.cbDesconto.setItemText(3, QCoreApplication.translate("MainWindow", u"15%", None))

        self.rbtnParcelado.setText(QCoreApplication.translate("MainWindow", u"Pagamento Parcelado", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Total a Pagar:", None))
        self.label_total.setText(QCoreApplication.translate("MainWindow", u"MZN 0,00", None))
        self.btnFinalizar.setText(QCoreApplication.translate("MainWindow", u"Finalizar Venda", None))
        self.btnCancelar.setText(QCoreApplication.translate("MainWindow", u"Cancelar Venda", None))
    # retranslateUi

