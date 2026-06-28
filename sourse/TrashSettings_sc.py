import sys
import json
import subprocess
import shutil

from PySide6.QtWidgets import QMainWindow, QApplication, QColorDialog

from screens.TrashSettings_ui import Ui_MainWindow
from scripts._setlogic import get_size
from scripts._findpath import json_path

import sys

class SettWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.updatesys()

        self.ui.Themetab.setEnabled(False) #удалить потом

        self.ui.editButton.clicked.connect(self.apply_size)
        self.ui.resetButton.clicked.connect(self.revert_size)

        # self.ui.verticalSlider.valueChanged.connect(self.testslider)
        # self.ui.pushButton_3.clicked.connect(self.changecashecolor)
        # self.ui.pushButton_4.clicked.connect(self.resetcolor)
        
# system
    def updatesys(self):
        get_size()

        with open(json_path, "r") as file:

            #sys
            data = json.load(file)

            self.ui.TrashBar.setMaximum(data["maxsize"])
            self.ui.TrashBar.setValue(data["currentsize"])

            self.ui.DocumentsBar.setValue((data["docsize"] / data["currentsize"] ) * 100)
            self.ui.ImagesBar   .setValue((data["imgsize"] / data["currentsize"] ) * 100)
            self.ui.MediaBar    .setValue((data["medsize"] / data["currentsize"] ) * 100)
            self.ui.SystemBar   .setValue((data["syssize"] / data["currentsize"] ) * 100)
            self.ui.OtherBar    .setValue((data["othsize"] / data["currentsize"] ) * 100)

            self.ui.label_currentSize.setText(str(data["currentsize"]))
            self.ui.lineEdit_maxSize.setText(str(data["maxsize"]))


            # #color
            # if not data["cachcolor"]:
            #     self.ui.progressBar.setStyleSheet("""QProgressBar::chunk {background-color:;}""")
            #     self.ui.progressBar_7.setStyleSheet("""QProgressBar::chunk {background-color:;}""")
            # else:
            #     self.ui.progressBar.setStyleSheet(f"""QProgressBar::chunk {{background-color: {data["cachcolor"]} ;}}""")
            #     self.ui.progressBar_7.setStyleSheet(f"""QProgressBar::chunk {{background-color: {data["cachcolor"]} ;}}""")


    def apply_size(self):

        with open(json_path, "r") as file:
            data = json.load(file)

        data['maxsize'] = int(self.ui.lineEdit_maxSize.text())
        
        with open(json_path, "w") as file:
            json.dump(data, file, indent=4)

        self.updatesys()

    def deafult_size(self):
        self.ui.lineEdit_maxSize("500000000")

    def revert_size(self):
        with open(json_path, "r") as file:
            data = json.load(file)

        self.ui.lineEdit_maxSize.setText(str(data["maxsize"]))

setapp = QApplication(sys.argv)
window1 = SettWindow()
window1.show()
sys.exit(setapp.exec())


# # design
#     def testslider(self, value):
#         self.ui.progressBar_7.setValue(value)



#     def changecashecolor(self):
#         color = QColorDialog.getColor()

#         with open("resourses/trashData.json", "r") as file:
#             data = json.load(file)

#         data['cachcolor'] = color.name()

#         with open("resourses/TrashData.json", "w") as file:
#             json.dump(data, file, indent=4)

#         self.updatesys()


#     def resetcolor(self):

#         with open("resourses/trashData.json", "r") as file:
#             data = json.load(file)

#         data['cachcolor'] = ""

#         with open("resourses/TrashData.json", "w") as file:
#             json.dump(data, file, indent=4)

#         self.updatesys()