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
from . import resourses_rc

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
        self.tabWidget.setContextMenuPolicy(Qt.ContextMenuPolicy.ActionsContextMenu)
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
        self.resetButton = QPushButton(self.Systemtab)
        self.resetButton.setObjectName(u"resetButton")
        self.resetButton.setEnabled(True)
        self.resetButton.setGeometry(QRect(460, 220, 51, 24))
        self.DocumentsBar = QProgressBar(self.Systemtab)
        self.DocumentsBar.setObjectName(u"DocumentsBar")
        self.DocumentsBar.setGeometry(QRect(300, 20, 211, 23))
        self.DocumentsBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 255);\n"
"}")
        self.DocumentsBar.setValue(24)
        self.editButton = QPushButton(self.Systemtab)
        self.editButton.setObjectName(u"editButton")
        self.editButton.setEnabled(True)
        self.editButton.setGeometry(QRect(400, 220, 51, 24))
        self.SystemBar = QProgressBar(self.Systemtab)
        self.SystemBar.setObjectName(u"SystemBar")
        self.SystemBar.setGeometry(QRect(300, 140, 211, 23))
        self.SystemBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(255, 170, 0);\n"
"}")
        self.SystemBar.setValue(24)
        self.horizontalLayoutWidget = QWidget(self.Systemtab)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(20, 210, 181, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_currentSize = QLabel(self.horizontalLayoutWidget)
        self.label_currentSize.setObjectName(u"label_currentSize")
        self.label_currentSize.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self.horizontalLayout_2.addWidget(self.label_currentSize)

        self.label_8 = QLabel(self.horizontalLayoutWidget)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_2.addWidget(self.label_8)

        self.lineEdit_maxSize = QLineEdit(self.horizontalLayoutWidget)
        self.lineEdit_maxSize.setObjectName(u"lineEdit_maxSize")
        self.lineEdit_maxSize.setEnabled(True)
        self.lineEdit_maxSize.setAcceptDrops(True)
        self.lineEdit_maxSize.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.lineEdit_maxSize.setMaxLength(32767)
        self.lineEdit_maxSize.setFrame(False)
        self.lineEdit_maxSize.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_maxSize.setDragEnabled(False)
        self.lineEdit_maxSize.setClearButtonEnabled(False)

        self.horizontalLayout_2.addWidget(self.lineEdit_maxSize)

        self.label_13 = QLabel(self.horizontalLayoutWidget)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_2.addWidget(self.label_13)

        self.MediaBar = QProgressBar(self.Systemtab)
        self.MediaBar.setObjectName(u"MediaBar")
        self.MediaBar.setGeometry(QRect(300, 100, 211, 23))
        self.MediaBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(0, 170, 0);\n"
"}")
        self.MediaBar.setValue(24)
        self.ImagesBar = QProgressBar(self.Systemtab)
        self.ImagesBar.setObjectName(u"ImagesBar")
        self.ImagesBar.setEnabled(True)
        self.ImagesBar.setGeometry(QRect(300, 60, 211, 23))
        self.ImagesBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(170, 0, 255);\n"
"}")
        self.ImagesBar.setValue(24)
        self.TrashBar = QProgressBar(self.Systemtab)
        self.TrashBar.setObjectName(u"TrashBar")
        self.TrashBar.setEnabled(True)
        self.TrashBar.setGeometry(QRect(30, 40, 158, 130))
        self.TrashBar.setValue(24)
        self.TrashBar.setOrientation(Qt.Orientation.Vertical)
        self.label = QLabel(self.Systemtab)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(220, 20, 61, 16))
        self.label_5 = QLabel(self.Systemtab)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(220, 180, 61, 16))
        self.OtherBar = QProgressBar(self.Systemtab)
        self.OtherBar.setObjectName(u"OtherBar")
        self.OtherBar.setGeometry(QRect(300, 180, 211, 23))
        self.OtherBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    background-color: rgb(138, 138, 138);\n"
"}")
        self.OtherBar.setValue(24)
        self.label_2 = QLabel(self.Systemtab)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(220, 60, 61, 16))
        self.img = QLabel(self.Systemtab)
        self.img.setObjectName(u"img")
        self.img.setGeometry(QRect(10, 10, 200, 200))
        self.img.setPixmap(QPixmap(u":/image/image.png"))
        self.img.setScaledContents(True)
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
        self.resetButton.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.editButton.setText(QCoreApplication.translate("MainWindow", u"Apply", None))
        self.label_currentSize.setText(QCoreApplication.translate("MainWindow", u"56565", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"B out of", None))
        self.lineEdit_maxSize.setInputMask("")
        self.lineEdit_maxSize.setText(QCoreApplication.translate("MainWindow", u"2586200", None))
        self.lineEdit_maxSize.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Set Maximum Can Size", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"B", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Documents", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Other", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Images", None))
        self.img.setText("")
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

