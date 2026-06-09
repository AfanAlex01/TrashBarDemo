# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TrashSettings.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QProgressBar, QPushButton, QSizePolicy,
    QStatusBar, QTabWidget, QWidget)
import resourses_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(550, 300)
        MainWindow.setMinimumSize(QSize(500, 0))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy)
        self.centralwidget.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.centralwidget.setContextMenuPolicy(Qt.ContextMenuPolicy.PreventContextMenu)
        self.progressBar_2 = QProgressBar(self.centralwidget)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setGeometry(QRect(290, 50, 211, 23))
        self.progressBar_2.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 255);\n"
"}")
        self.progressBar_2.setValue(24)
        self.progressBar_3 = QProgressBar(self.centralwidget)
        self.progressBar_3.setObjectName(u"progressBar_3")
        self.progressBar_3.setGeometry(QRect(290, 90, 211, 23))
        self.progressBar_3.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(170, 0, 255);\n"
"}")
        self.progressBar_3.setValue(24)
        self.progressBar_4 = QProgressBar(self.centralwidget)
        self.progressBar_4.setObjectName(u"progressBar_4")
        self.progressBar_4.setGeometry(QRect(290, 130, 211, 23))
        self.progressBar_4.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 0);\n"
"}")
        self.progressBar_4.setValue(24)
        self.progressBar_5 = QProgressBar(self.centralwidget)
        self.progressBar_5.setObjectName(u"progressBar_5")
        self.progressBar_5.setGeometry(QRect(290, 170, 211, 23))
        self.progressBar_5.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(255, 170, 0);\n"
"}")
        self.progressBar_5.setValue(24)
        self.progressBar_6 = QProgressBar(self.centralwidget)
        self.progressBar_6.setObjectName(u"progressBar_6")
        self.progressBar_6.setGeometry(QRect(290, 210, 211, 23))
        self.progressBar_6.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(138, 138, 138);\n"
"}")
        self.progressBar_6.setValue(24)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(210, 50, 61, 16))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(210, 90, 61, 16))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(210, 130, 71, 16))
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(210, 170, 61, 16))
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(210, 210, 61, 16))
        self.progressBar = QProgressBar(self.centralwidget)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(20, 70, 158, 130))
        self.progressBar.setValue(24)
        self.progressBar.setOrientation(Qt.Orientation.Vertical)
        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(0, 40, 200, 200))
        self.label_6.setPixmap(QPixmap(u":/image/image.png"))
        self.label_6.setScaledContents(True)
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setEnabled(False)
        self.pushButton.setGeometry(QRect(140, 250, 51, 24))
        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setEnabled(False)
        self.pushButton_2.setGeometry(QRect(200, 250, 51, 24))
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(0, -1, 611, 31))
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.North)
        self.tabWidget.setTabShape(QTabWidget.TabShape.Rounded)
        self.Systemtab = QWidget()
        self.Systemtab.setObjectName(u"Systemtab")
        self.tabWidget.addTab(self.Systemtab, "")
        self.Themetab = QWidget()
        self.Themetab.setObjectName(u"Themetab")
        self.tabWidget.addTab(self.Themetab, "")
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(20, 240, 108, 41))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.horizontalLayoutWidget)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout.addWidget(self.label_8)

        self.lineEdit_2 = QLineEdit(self.horizontalLayoutWidget)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setEnabled(True)
        self.lineEdit_2.setAcceptDrops(True)
        self.lineEdit_2.setFrame(False)
        self.lineEdit_2.setDragEnabled(False)
        self.lineEdit_2.setClearButtonEnabled(False)

        self.horizontalLayout.addWidget(self.lineEdit_2)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Documents", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Images", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Audio/Video", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"System", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Other", None))
        self.label_6.setText("")
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Apply", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Systemtab), QCoreApplication.translate("MainWindow", u"System", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Themetab), QCoreApplication.translate("MainWindow", u"Theme", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"56565 of", None))
        self.lineEdit_2.setInputMask("")
        self.lineEdit_2.setText(QCoreApplication.translate("MainWindow", u"25862", None))
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Set Maximum Can Size", None))
    # retranslateUi

