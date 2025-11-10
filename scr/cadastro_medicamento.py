# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'cadastrarMedicamento1.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_CadastrarMedicamento(object):
    def setupUi(self, CadastrarMedicamento):
        if not CadastrarMedicamento.objectName():
            CadastrarMedicamento.setObjectName(u"CadastrarMedicamento")
        CadastrarMedicamento.resize(624, 607)
        CadastrarMedicamento.setMinimumSize(QSize(500, 450))
        CadastrarMedicamento.setStyleSheet(u"QWidget {\n"
"    background-color: #e3f2fd;\n"
"    font-family: 'Segoe UI', Arial, sans-serif;\n"
"}\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    padding: 12px;\n"
"    font-weight: 600;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1976D2;\n"
"}\n"
"\n"
"QLineEdit, QSpinBox, QComboBox, QDateEdit {\n"
"    border: 2px solid #e0e0e0;\n"
"    border-radius: 6px;\n"
"    padding: 8px 12px;\n"
"    font-size: 14px;\n"
"    background-color: white;\n"
"}\n"
"\n"
"QLineEdit:focus, QSpinBox:focus, QComboBox:focus, QDateEdit:focus {\n"
"    border-color: #2196F3;\n"
"}\n"
"\n"
"QLabel {\n"
"    font-weight: 600;\n"
"    color: #333;\n"
"    margin-bottom: 4px;\n"
"}\n"
"\n"
"QFrame {\n"
"    border-radius: 8px;\n"
"}")
        self.gridLayout_2 = QGridLayout(CadastrarMedicamento)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnVoltar = QPushButton(CadastrarMedicamento)
        self.btnVoltar.setObjectName(u"btnVoltar")
        self.btnVoltar.setStyleSheet(u"background-color: #757575;\n"
"color: white;\n"
"padding: 8px 16px;")

        self.horizontalLayout.addWidget(self.btnVoltar)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.label_titulo = QLabel(CadastrarMedicamento)
        self.label_titulo.setObjectName(u"label_titulo")
        self.label_titulo.setStyleSheet(u"font-size: 20px;\n"
"font-weight: bold;\n"
"color: #1976d2;")

        self.horizontalLayout.addWidget(self.label_titulo)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)


        self.verticalLayout_9.addLayout(self.horizontalLayout)

        self.frame_formulario = QFrame(CadastrarMedicamento)
        self.frame_formulario.setObjectName(u"frame_formulario")
        self.frame_formulario.setStyleSheet(u"background-color: white;\n"
"border-radius: 12px;\n"
"padding: 20px;\n"
"border: 1px solid #e0e0e0;")
        self.frame_formulario.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_formulario.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout = QGridLayout(self.frame_formulario)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_nome = QLabel(self.frame_formulario)
        self.label_nome.setObjectName(u"label_nome")

        self.verticalLayout.addWidget(self.label_nome)

        self.lineEdit_nome = QLineEdit(self.frame_formulario)
        self.lineEdit_nome.setObjectName(u"lineEdit_nome")
        self.lineEdit_nome.setMaxLength(100)

        self.verticalLayout.addWidget(self.lineEdit_nome)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_fornecedor = QLabel(self.frame_formulario)
        self.label_fornecedor.setObjectName(u"label_fornecedor")

        self.verticalLayout_2.addWidget(self.label_fornecedor)

        self.comboBox_fornecedor = QComboBox(self.frame_formulario)
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.addItem("")
        self.comboBox_fornecedor.setObjectName(u"comboBox_fornecedor")

        self.verticalLayout_2.addWidget(self.comboBox_fornecedor)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)


        self.verticalLayout_6.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_preco_compra = QLabel(self.frame_formulario)
        self.label_preco_compra.setObjectName(u"label_preco_compra")

        self.verticalLayout_3.addWidget(self.label_preco_compra)

        self.lineEdit_preco_compra = QLineEdit(self.frame_formulario)
        self.lineEdit_preco_compra.setObjectName(u"lineEdit_preco_compra")

        self.verticalLayout_3.addWidget(self.lineEdit_preco_compra)


        self.horizontalLayout_4.addLayout(self.verticalLayout_3)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_preco_venda = QLabel(self.frame_formulario)
        self.label_preco_venda.setObjectName(u"label_preco_venda")

        self.verticalLayout_4.addWidget(self.label_preco_venda)

        self.lineEdit_preco_venda = QLineEdit(self.frame_formulario)
        self.lineEdit_preco_venda.setObjectName(u"lineEdit_preco_venda")

        self.verticalLayout_4.addWidget(self.lineEdit_preco_venda)


        self.horizontalLayout_4.addLayout(self.verticalLayout_4)


        self.verticalLayout_6.addLayout(self.horizontalLayout_4)


        self.verticalLayout_7.addLayout(self.verticalLayout_6)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_quantidade = QLabel(self.frame_formulario)
        self.label_quantidade.setObjectName(u"label_quantidade")

        self.verticalLayout_5.addWidget(self.label_quantidade)

        self.spinBox_quantidade = QSpinBox(self.frame_formulario)
        self.spinBox_quantidade.setObjectName(u"spinBox_quantidade")
        self.spinBox_quantidade.setMinimum(0)
        self.spinBox_quantidade.setMaximum(9999)
        self.spinBox_quantidade.setValue(1)

        self.verticalLayout_5.addWidget(self.spinBox_quantidade)


        self.horizontalLayout_5.addLayout(self.verticalLayout_5)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_validade = QLabel(self.frame_formulario)
        self.label_validade.setObjectName(u"label_validade")

        self.verticalLayout_8.addWidget(self.label_validade)

        self.dateEdit_validade = QDateEdit(self.frame_formulario)
        self.dateEdit_validade.setObjectName(u"dateEdit_validade")
        self.dateEdit_validade.setMaximumDate(QDate(2030, 12, 31))
        self.dateEdit_validade.setMinimumDate(QDate(2024, 1, 1))
        self.dateEdit_validade.setCalendarPopup(True)
        self.dateEdit_validade.setDate(QDate(2025, 12, 31))

        self.verticalLayout_8.addWidget(self.dateEdit_validade)


        self.horizontalLayout_5.addLayout(self.verticalLayout_8)


        self.horizontalLayout_6.addLayout(self.horizontalLayout_5)

        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_codigo = QLabel(self.frame_formulario)
        self.label_codigo.setObjectName(u"label_codigo")

        self.verticalLayout_13.addWidget(self.label_codigo)

        self.lineEdit_codigo = QLineEdit(self.frame_formulario)
        self.lineEdit_codigo.setObjectName(u"lineEdit_codigo")
        self.lineEdit_codigo.setMaxLength(20)

        self.verticalLayout_13.addWidget(self.lineEdit_codigo)


        self.horizontalLayout_6.addLayout(self.verticalLayout_13)


        self.verticalLayout_7.addLayout(self.horizontalLayout_6)


        self.gridLayout.addLayout(self.verticalLayout_7, 0, 0, 1, 1)


        self.verticalLayout_9.addWidget(self.frame_formulario)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)

        self.btnCadastrar = QPushButton(CadastrarMedicamento)
        self.btnCadastrar.setObjectName(u"btnCadastrar")
        self.btnCadastrar.setStyleSheet(u"background-color: #4caf50;\n"
"color: white;\n"
"font-weight: bold;\n"
"font-size: 16px;\n"
"padding: 15px 30px;")

        self.horizontalLayout_3.addWidget(self.btnCadastrar)

        self.btnLimpar = QPushButton(CadastrarMedicamento)
        self.btnLimpar.setObjectName(u"btnLimpar")
        self.btnLimpar.setStyleSheet(u"background-color: #ff9800;\n"
"color: white;\n"
"font-weight: bold;\n"
"padding: 15px 25px;")

        self.horizontalLayout_3.addWidget(self.btnLimpar)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)


        self.verticalLayout_9.addLayout(self.horizontalLayout_3)


        self.gridLayout_2.addLayout(self.verticalLayout_9, 0, 0, 1, 1)


        self.retranslateUi(CadastrarMedicamento)

        QMetaObject.connectSlotsByName(CadastrarMedicamento)
    # setupUi

    def retranslateUi(self, CadastrarMedicamento):
        CadastrarMedicamento.setWindowTitle(QCoreApplication.translate("CadastrarMedicamento", u"Cadastrar Medicamento", None))
#if QT_CONFIG(tooltip)
        self.btnVoltar.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Voltar para a tela anterior", None))
#endif // QT_CONFIG(tooltip)
        self.btnVoltar.setText(QCoreApplication.translate("CadastrarMedicamento", u"Voltar", None))
        self.label_titulo.setText(QCoreApplication.translate("CadastrarMedicamento", u"Cadastrar Novo Medicamento", None))
#if QT_CONFIG(tooltip)
        self.label_nome.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Digite o nome comercial do medicamento", None))
#endif // QT_CONFIG(tooltip)
        self.label_nome.setText(QCoreApplication.translate("CadastrarMedicamento", u"Nome do Medicamento *", None))
        self.lineEdit_nome.setPlaceholderText(QCoreApplication.translate("CadastrarMedicamento", u"Ex: Paracetamol 500mg", None))
#if QT_CONFIG(tooltip)
        self.label_fornecedor.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Selecione o fornecedor do medicamento", None))
#endif // QT_CONFIG(tooltip)
        self.label_fornecedor.setText(QCoreApplication.translate("CadastrarMedicamento", u"Fornecedor *", None))
        self.comboBox_fornecedor.setItemText(0, QCoreApplication.translate("CadastrarMedicamento", u"Selecione um fornecedor", None))
        self.comboBox_fornecedor.setItemText(1, QCoreApplication.translate("CadastrarMedicamento", u"EMS", None))
        self.comboBox_fornecedor.setItemText(2, QCoreApplication.translate("CadastrarMedicamento", u"Eurofarma", None))
        self.comboBox_fornecedor.setItemText(3, QCoreApplication.translate("CadastrarMedicamento", u"Ache", None))
        self.comboBox_fornecedor.setItemText(4, QCoreApplication.translate("CadastrarMedicamento", u"Neo Quimica", None))
        self.comboBox_fornecedor.setItemText(5, QCoreApplication.translate("CadastrarMedicamento", u"Medley", None))

#if QT_CONFIG(tooltip)
        self.label_preco_compra.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Preco de custo do medicamento", None))
#endif // QT_CONFIG(tooltip)
        self.label_preco_compra.setText(QCoreApplication.translate("CadastrarMedicamento", u"Preco de Compra (MZN) *", None))
        self.lineEdit_preco_compra.setPlaceholderText(QCoreApplication.translate("CadastrarMedicamento", u"0,00", None))
#if QT_CONFIG(tooltip)
        self.label_preco_venda.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Preco de venda ao consumidor", None))
#endif // QT_CONFIG(tooltip)
        self.label_preco_venda.setText(QCoreApplication.translate("CadastrarMedicamento", u"Preco de Venda (MZN) *", None))
        self.lineEdit_preco_venda.setPlaceholderText(QCoreApplication.translate("CadastrarMedicamento", u"0,00", None))
#if QT_CONFIG(tooltip)
        self.label_quantidade.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Quantidade inicial em estoque", None))
#endif // QT_CONFIG(tooltip)
        self.label_quantidade.setText(QCoreApplication.translate("CadastrarMedicamento", u"Quantidade em Estoque *", None))
        self.spinBox_quantidade.setSuffix(QCoreApplication.translate("CadastrarMedicamento", u" unidades", None))
#if QT_CONFIG(tooltip)
        self.label_validade.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Data de validade do lote", None))
#endif // QT_CONFIG(tooltip)
        self.label_validade.setText(QCoreApplication.translate("CadastrarMedicamento", u"Data de Validade *", None))
#if QT_CONFIG(tooltip)
        self.label_codigo.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Codigo de barras do produto (opcional)", None))
#endif // QT_CONFIG(tooltip)
        self.label_codigo.setText(QCoreApplication.translate("CadastrarMedicamento", u"Codigo de Barras", None))
        self.lineEdit_codigo.setPlaceholderText(QCoreApplication.translate("CadastrarMedicamento", u"Ex:78914605opcional)", None))
#if QT_CONFIG(tooltip)
        self.btnCadastrar.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Salvar novo medicamento no sistema", None))
#endif // QT_CONFIG(tooltip)
        self.btnCadastrar.setText(QCoreApplication.translate("CadastrarMedicamento", u"Cadastrar Medicamento", None))
#if QT_CONFIG(tooltip)
        self.btnLimpar.setToolTip(QCoreApplication.translate("CadastrarMedicamento", u"Limpar todos os campos do formulario", None))
#endif // QT_CONFIG(tooltip)
        self.btnLimpar.setText(QCoreApplication.translate("CadastrarMedicamento", u"Limpar Campos", None))
    # retranslateUi

