import sys
import json
import subprocess 

from PySide6.QtWidgets import QMainWindow, QApplication
from PySide6.QtCore import Qt

from MainTrashWidget_ui import Ui_Form
from _setlogic import get_size

class TrashWidget(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.updateget()

        
        
    def updateget(self):
        get_size()

        with open("resourses/trashData.json", "r") as file:

            data = json.load(file)

            self.ui.progressBar.setMaximum(data["maxsize"])
            self.ui.progressBar.setValue(data["currentsize"])

            if not data["cachcolor"]:
                self.ui.progressBar.setStyleSheet("""QProgressBar::chunk {background-color:;}""")
            else:
                self.ui.progressBar.setStyleSheet(f"""QProgressBar::chunk {{background-color: {data["cachcolor"]} ;}}""")



    
    def mousePressEvent(self, event):
        super().mousePressEvent(event)

        if event.button() == Qt.LeftButton:
            self.updateget()


    def mouseDoubleClickEvent(self, event):
        super().mouseDoubleClickEvent(event)
        
        if event.button() == Qt.LeftButton:
            subprocess.Popen([sys.executable, "resourses/SettingsWindow.py"])



app = QApplication(sys.argv)
ico = TrashWidget()
ico.show()
sys.exit(app.exec())