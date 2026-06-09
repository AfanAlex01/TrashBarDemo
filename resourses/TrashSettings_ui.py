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
    QSlider, QStatusBar, QTabWidget, QWidget)
import resourses_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(550, 301)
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
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(0, -1, 610, 300))
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.North)
        self.tabWidget.setTabShape(QTabWidget.TabShape.Rounded)
        self.Systemtab = QWidget()
        self.Systemtab.setObjectName(u"Systemtab")
        self.label_4 = QLabel(self.Systemtab)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(220, 140, 61, 16))
        self.label_3 = QLabel(self.Systemtab)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(220, 100, 71, 16))
        self.pushButton_2 = QPushButton(self.Systemtab)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setEnabled(True)
        self.pushButton_2.setGeometry(QRect(460, 220, 51, 24))
        self.progressBar_2 = QProgressBar(self.Systemtab)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setGeometry(QRect(300, 20, 211, 23))
        self.progressBar_2.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 255);\n"
"}")
        self.progressBar_2.setValue(24)
        self.pushButton = QPushButton(self.Systemtab)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setEnabled(True)
        self.pushButton.setGeometry(QRect(400, 220, 51, 24))
        self.progressBar_5 = QProgressBar(self.Systemtab)
        self.progressBar_5.setObjectName(u"progressBar_5")
        self.progressBar_5.setGeometry(QRect(300, 140, 211, 23))
        self.progressBar_5.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(255, 170, 0);\n"
"}")
        self.progressBar_5.setValue(24)
        self.horizontalLayoutWidget = QWidget(self.Systemtab)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(217, 210, 171, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_9 = QLabel(self.horizontalLayoutWidget)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_2.addWidget(self.label_9)

        self.lineEdit_3 = QLineEdit(self.horizontalLayoutWidget)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setEnabled(True)
        self.lineEdit_3.setAcceptDrops(True)
        self.lineEdit_3.setFrame(False)
        self.lineEdit_3.setDragEnabled(False)
        self.lineEdit_3.setClearButtonEnabled(False)

        self.horizontalLayout_2.addWidget(self.lineEdit_3)

        self.progressBar_4 = QProgressBar(self.Systemtab)
        self.progressBar_4.setObjectName(u"progressBar_4")
        self.progressBar_4.setGeometry(QRect(300, 100, 211, 23))
        self.progressBar_4.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 0);\n"
"}")
        self.progressBar_4.setValue(24)
        self.progressBar_3 = QProgressBar(self.Systemtab)
        self.progressBar_3.setObjectName(u"progressBar_3")
        self.progressBar_3.setGeometry(QRect(300, 60, 211, 23))
        self.progressBar_3.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(170, 0, 255);\n"
"}")
        self.progressBar_3.setValue(24)
        self.progressBar = QProgressBar(self.Systemtab)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(30, 40, 158, 130))
        self.progressBar.setValue(24)
        self.progressBar.setOrientation(Qt.Orientation.Vertical)
        self.label = QLabel(self.Systemtab)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(220, 20, 61, 16))
        self.label_5 = QLabel(self.Systemtab)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(220, 180, 61, 16))
        self.progressBar_6 = QProgressBar(self.Systemtab)
        self.progressBar_6.setObjectName(u"progressBar_6")
        self.progressBar_6.setGeometry(QRect(300, 180, 211, 23))
        self.progressBar_6.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(138, 138, 138);\n"
"}")
        self.progressBar_6.setValue(24)
        self.label_2 = QLabel(self.Systemtab)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(220, 60, 61, 16))
        self.label_6 = QLabel(self.Systemtab)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(10, 10, 200, 200))
        self.label_6.setPixmap(QPixmap(u":/image/image.png"))
        self.label_6.setScaledContents(True)
        self.tabWidget.addTab(self.Systemtab, "")
        self.Themetab = QWidget()
        self.Themetab.setObjectName(u"Themetab")
        self.verticalSlider = QSlider(self.Themetab)
        self.verticalSlider.setObjectName(u"verticalSlider")
        self.verticalSlider.setGeometry(QRect(210, 30, 22, 160))
        self.verticalSlider.setValue(30)
        self.verticalSlider.setOrientation(Qt.Orientation.Vertical)
        self.label_7 = QLabel(self.Themetab)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(10, 10, 200, 200))
        self.label_7.setPixmap(QPixmap(u":/image/image.png"))
        self.label_7.setScaledContents(True)
        self.pushButton_3 = QPushButton(self.Themetab)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(420, 40, 91, 24))
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(4, 179, 27);\n"
"}")
        self.pushButton_5 = QPushButton(self.Themetab)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(420, 120, 91, 24))
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"    background-color:rgb(188, 188, 188);\n"
"}")
        self.label_10 = QLabel(self.Themetab)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(340, 120, 61, 16))
        self.progressBar_7 = QProgressBar(self.Themetab)
        self.progressBar_7.setObjectName(u"progressBar_7")
        self.progressBar_7.setGeometry(QRect(30, 40, 158, 130))
        self.progressBar_7.setValue(24)
        self.progressBar_7.setOrientation(Qt.Orientation.Vertical)
        self.label_11 = QLabel(self.Themetab)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(340, 80, 61, 16))
        self.pushButton_4 = QPushButton(self.Themetab)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setEnabled(True)
        self.pushButton_4.setGeometry(QRect(460, 220, 51, 24))
        self.pushButton_6 = QPushButton(self.Themetab)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setGeometry(QRect(420, 80, 91, 24))
        self.pushButton_6.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(234, 234, 234);\n"
"}")
        self.label_12 = QLabel(self.Themetab)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(340, 40, 61, 16))
        self.pushButton_7 = QPushButton(self.Themetab)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setEnabled(True)
        self.pushButton_7.setGeometry(QRect(400, 220, 51, 24))
        self.tabWidget.addTab(self.Themetab, "")
        self.progressBar_7.raise_()
        self.verticalSlider.raise_()
        self.label_7.raise_()
        self.pushButton_3.raise_()
        self.pushButton_5.raise_()
        self.label_10.raise_()
        self.label_11.raise_()
        self.pushButton_4.raise_()
        self.pushButton_6.raise_()
        self.label_12.raise_()
        self.pushButton_7.raise_()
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
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"System", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Audio/Video", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Apply", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"56565 of", None))
        self.lineEdit_3.setInputMask("")
        self.lineEdit_3.setText(QCoreApplication.translate("MainWindow", u"2586200", None))
        self.lineEdit_3.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Set Maximum Can Size", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Documents", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Other", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Images", None))
        self.label_6.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Systemtab), QCoreApplication.translate("MainWindow", u"System", None))
        self.label_7.setText("")
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"Deafult", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Deafult", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Border", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Backround", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"Deafult", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Cache", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"Apply", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Themetab), QCoreApplication.translate("MainWindow", u"Theme", None))
    # retranslateUi

