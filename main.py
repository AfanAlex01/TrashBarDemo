import sys
import json
import subprocess 
from pathlib import Path

from PySide6.QtWidgets import QMainWindow, QApplication, QMenu
from PySide6.QtCore import Qt

from sourse.screens.TrashWidget_ui import Ui_Form
from sourse.scripts._setlogic import get_size2
from sourse.scripts._findpath import json_path

class TrashWidget(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.ui = Ui_Form()
        self.ui.setupUi(self)
        
        self.ui.label.customContextMenuRequested.connect(self.context_menu)

        self.get_update()

    
    def context_menu(self, position):
        menu = QMenu()

        act_update = menu.addAction("Update")
        act_settings = menu.addAction("Settings")

        action = menu.exec(self.ui.label.mapToGlobal(position))

        if action == act_update:
            self.get_update()
        elif action == act_settings:
            subprocess.Popen([sys.executable, "sourse/TrashSettings_sc.py"])


    def get_update(self):

        get_size2()

        with open(json_path, "r") as file:

            data = json.load(file)

            self.ui.progressBar.setMaximum(data["maxsize"])
            self.ui.progressBar.setValue(data["currentsize"])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ico = TrashWidget()
    ico.show()
    sys.exit(app.exec())