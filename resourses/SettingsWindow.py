import sys
import json
import subprocess

from PySide6.QtWidgets import QMainWindow, QApplication, QColorDialog
from TrashSettings_ui import Ui_MainWindow

from _setlogic import get_size

class SettWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.updatesys()

        self.deafultsize = 2586200

        self.ui.pushButton.clicked.connect(self.edittrashsize)
        self.ui.pushButton_2.clicked.connect(self.resetsize)

        self.ui.verticalSlider.valueChanged.connect(self.testslider)
        self.ui.pushButton_3.clicked.connect(self.changecashecolor)
        self.ui.pushButton_4.clicked.connect(self.resetcolor)
        
# system
    def updatesys(self):
        get_size()

        with open("resourses/trashData.json", "r") as file:

            #sys

            data = json.load(file)

            self.ui.progressBar.setMaximum(data["maxsize"])
            self.ui.progressBar.setValue(data["currentsize"])

            self.ui.progressBar_2.setValue((data["docsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_3.setValue((data["imgsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_4.setValue((data["medsize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_5.setValue((data["syssize"] / data["currentsize"] ) * 100)
            self.ui.progressBar_6.setValue((data["othsize"] / data["currentsize"] ) * 100)

            self.ui.lineEdit_3.setText(str(data["maxsize"]))


            #color

            if not data["cachcolor"]:
                self.ui.progressBar.setStyleSheet("""QProgressBar::chunk {background-color:;}""")
                self.ui.progressBar_7.setStyleSheet("""QProgressBar::chunk {background-color:;}""")
            else:
                self.ui.progressBar.setStyleSheet(f"""QProgressBar::chunk {{background-color: {data["cachcolor"]} ;}}""")
                self.ui.progressBar_7.setStyleSheet(f"""QProgressBar::chunk {{background-color: {data["cachcolor"]} ;}}""")

            


    def edittrashsize(self): #1258620

        with open("resourses/trashData.json", "r") as file:
            data = json.load(file)

        data['maxsize'] = int(self.ui.lineEdit_3.text())
        
        with open("resourses/TrashData.json", "w") as file:
            json.dump(data, file, indent=4)

        self.updatesys()



    def resetsize(self):

        with open("resourses/trashData.json", "r") as file:
            data = json.load(file)

        data['maxsize'] = self.deafultsize

        with open("resourses/TrashData.json", "w") as file:
            json.dump(data, file, indent=4)

        self.ui.lineEdit_3.setText(str(self.deafultsize))

        self.updatesys()



# design
    def testslider(self, value):
        self.ui.progressBar_7.setValue(value)



    def changecashecolor(self):
        color = QColorDialog.getColor()

        with open("resourses/trashData.json", "r") as file:
            data = json.load(file)

        data['cachcolor'] = color.name()

        with open("resourses/TrashData.json", "w") as file:
            json.dump(data, file, indent=4)

        self.updatesys()


    def resetcolor(self):

        with open("resourses/trashData.json", "r") as file:
            data = json.load(file)

        data['cachcolor'] = ""

        with open("resourses/TrashData.json", "w") as file:
            json.dump(data, file, indent=4)

        self.updatesys()

        

        


setapp = QApplication(sys.argv)
window1 = SettWindow()
window1.show()
sys.exit(setapp.exec())