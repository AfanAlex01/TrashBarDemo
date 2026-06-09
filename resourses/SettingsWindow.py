import sys
import json
import os

from PySide6.QtWidgets import QMainWindow, QApplication
from TrashSettings_ui import Ui_MainWindow

from _setlogic import get_size

class SettWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.updateget()

    def updateget(self):

        get_size()

        with open("resourses/TrashData.json", "r") as file:

            data = json.load(file)

            self.ui.progressBar.setMaximum(data["maxsize"])
            self.ui.progressBar.setValue(data["currentsize"])

            self.ui.progressBar_2.setValue((data["docsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_3.setValue((data["imgsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_4.setValue((data["medsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_5.setValue((data["syssize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_6.setValue((data["othsize"] / data["currentsize"] ) * 100)


setapp = QApplication(sys.argv)
window1 = SettWindow()
window1.show()
sys.exit(setapp.exec())