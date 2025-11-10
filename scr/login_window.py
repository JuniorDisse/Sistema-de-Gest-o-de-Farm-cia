# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_1.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_Login(object):
    def setupUi(self, Login):
        if not Login.objectName():
            Login.setObjectName(u"Login")
        Login.resize(433, 477)
        Login.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        Login.setStyleSheet(u"background-color: rgb(31, 149, 239);")
        self.frame = QFrame(Login)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(20, 110, 381, 281))
        self.frame.setStyleSheet(u"background-color: rgba(0, 0, 0,0.2);")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.txt_user = QLineEdit(self.frame)
        self.txt_user.setObjectName(u"txt_user")
        self.txt_user.setGeometry(QRect(70, 120, 271, 21))
        font = QFont()
        font.setPointSize(12)
        self.txt_user.setFont(font)
        self.txt_user.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.txt_user.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.txt_password = QLineEdit(self.frame)
        self.txt_password.setObjectName(u"txt_password")
        self.txt_password.setGeometry(QRect(70, 170, 271, 21))
        self.txt_password.setFont(font)
        self.txt_password.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.txt_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.txt_password.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.btn_login = QPushButton(self.frame)
        self.btn_login.setObjectName(u"btn_login")
        self.btn_login.setGeometry(QRect(160, 210, 91, 31))
        self.btn_login.setFont(font)
        self.btn_login.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_login.setStyleSheet(u"QPushButton{\n"
"	background-color: rgb(0, 0, 0);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius:10px\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(255, 255, 255);\n"
"	color: rgb(0, 0, 0);\n"
"}")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(150, 10, 101, 91))
        self.label.setStyleSheet(u"")
        self.label.setPixmap(QPixmap(u"img/user.png"))
        self.label.setScaledContents(True)
        self.label.raise_()
        self.txt_user.raise_()
        self.txt_password.raise_()
        self.btn_login.raise_()
        self.label_2 = QLabel(Login)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(140, 60, 171, 41))
        font1 = QFont()
        font1.setFamilies([u"Georgia"])
        font1.setPointSize(24)
        self.label_2.setFont(font1)
        self.label_2.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.label_2.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_rodape = QLabel(Login)
        self.label_rodape.setObjectName(u"label_rodape")
        self.label_rodape.setGeometry(QRect(30, 430, 371, 20))
        self.label_rodape.setStyleSheet(u"color: rgba(255, 255, 255, 0.6);\n"
"font-size: 12px;")
        self.label_rodape.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_2.raise_()
        self.frame.raise_()
        self.label_rodape.raise_()
        QWidget.setTabOrder(self.txt_user, self.txt_password)
        QWidget.setTabOrder(self.txt_password, self.btn_login)

        self.retranslateUi(Login)

        QMetaObject.connectSlotsByName(Login)
    # setupUi

    def retranslateUi(self, Login):
        Login.setWindowTitle(QCoreApplication.translate("Login", u"Form", None))
        self.txt_user.setPlaceholderText(QCoreApplication.translate("Login", u"User", None))
        self.txt_password.setPlaceholderText(QCoreApplication.translate("Login", u"Password", None))
        self.btn_login.setText(QCoreApplication.translate("Login", u"Login", None))
        self.label.setText("")
        self.label_2.setText(QCoreApplication.translate("Login", u"DEV:CoD", None))
        self.label_rodape.setText(QCoreApplication.translate("Login", u"\u00a9 AJ INVESTMENT - Todos os direitos reservados", None))
    # retranslateUi

