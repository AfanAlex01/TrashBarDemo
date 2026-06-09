import sys
import os
import json

from PySide6.QtWidgets import QMainWindow, QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QMouseEvent

from resourses.MainTrashWidget_ui import Ui_Form
from scripts._setlogic import get_size

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.updateget()
        
        
    def updateget(self):
        
        get_size()

        with open("resourses/TrashData.json", "r") as file:

            data = json.load(file)

            self.ui.progressBar.setMaximum(data["maxsize"])
            self.ui.progressBar.setValue(data["currentsize"])

    
    def mousePressEvent(self, event):
        super().mousePressEvent(event)

        if event.button() == Qt.LeftButton:
            self.updateget()


    def mouseDoubleClickEvent(self, event):
        super().mouseDoubleClickEvent(event)
        
        if event.button() == Qt.LeftButton:
            print("Left double click detected!")


        




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())