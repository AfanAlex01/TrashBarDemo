# from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QStackedWidget

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()

#         self.stack = QStackedWidget()

#         page1 = QWidget()
#         layout1 = QVBoxLayout(page1)
#         btn1 = QPushButton("Go to page 2")
#         layout1.addWidget(btn1)

#         page2 = QWidget()
#         layout2 = QVBoxLayout(page2)
#         btn2 = QPushButton("Go to page 1")
#         layout2.addWidget(btn2)

#         self.stack.addWidget(page1)
#         self.stack.addWidget(page2)

#         btn1.clicked.connect(lambda: self.stack.setCurrentIndex(1))
#         btn2.clicked.connect(lambda: self.stack.setCurrentIndex(0))

#         self.setCentralWidget(self.stack)

# app = QApplication([])
# w = MainWindow()
# w.show()
# app.exec()



import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QColorDialog, QVBoxLayout
from PySide6.QtGui import QColor

class ColorPickerWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        self.color_button = QPushButton("Pick Color")
        self.color_button.clicked.connect(self.pick_color)
        
        # Set initial color
        self.current_color = QColor(255, 255, 255)  # White
        self.update_button_color()
        
        layout = QVBoxLayout()
        layout.addWidget(self.color_button)
        self.setLayout(layout)
    
    def pick_color(self):
        color = QColorDialog.getColor(self.current_color, self, "Select Color")
        if color.isValid():
            self.current_color = color
            self.update_button_color()
            print(f"Selected color: {color.name()}")
    
    def update_button_color(self):
        self.color_button.setStyleSheet(
            f"background-color: {self.current_color.name()};"
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = ColorPickerWidget()
    widget.show()
    sys.exit(app.exec())


# import os

# def get_shallow_folder_size(folder_path):
#     total_size = 0
#     with os.scandir(folder_path) as entries:
#         for entry in entries:
#             if entry.is_file():
#                 total_size += entry.stat().st_size
#     return total_size

# path = "./resourses"
# print(f"Top-level Size: {get_shallow_folder_size(path)} bytes")



# import json

# trashdata = {"maxsize": 25862, "curentsize": 0, 
             
#              "docsize": 0, "imgsize": 0, "medsize": 0, "syssize": 0,
#              "othsize": 0,
             
#              "cachcolor": "", "backcolor": "", "bordcolor": ""}

# with open("resourses/TrashData.json", "w") as f:
#     json.dump(trashdata, f, indent=4)  # indent=4 for pretty formatting



# from PySide6.QtWidgets import QWidget
# from PySide6.QtCore import QTimer
# from PySide6.QtGui import QMouseEvent

# class MyWidget(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.click_timer = QTimer()
#         self.click_timer.setInterval(300)  # System double-click timeout
#         self.click_timer.timeout.connect(self.handleSingleClick)
#         self.is_double_click = False
    
#     def mousePressEvent(self, event: QMouseEvent) -> None:
#         self.is_double_click = False
#         self.click_timer.start()
#         super().mousePressEvent(event)
    
#     def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
#         self.is_double_click = True
#         self.click_timer.stop()
#         print("Double click!")
#         super().mouseDoubleClickEvent(event)
    
#     def handleSingleClick(self) -> None:
#         if not self.is_double_click:
#             print("Single click!")
#         self.click_timer.stop()


# from PySide6.QtWidgets import QApplication, QWidget
# from PySide6.QtCore import Qt

# app = QApplication()

# class ClickableWidget(QWidget):
#     def mousePressEvent(self, event):
#         if event.button() == Qt.LeftButton:
#             print("Left click detected!")
#         elif event.button() == Qt.RightButton:
#             print("Right click detected!")
#         super().mousePressEvent(event)

# widget = ClickableWidget()
# widget.resize(300, 200)
# widget.show()

# app.exec()



# import sys
# from PySide6.QtCore import Qt
# from PySide6.QtWidgets import QApplication, QMainWindow, QSlider, QVBoxLayout, QWidget, QLabel

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         # ... setup layout with self.slider = QSlider(Qt.Horizontal) ...
#         self.slider.setRange(0, 100)
#         self.slider.valueChanged.connect(self.update_label)
#         # ... rest of setup ...

#     def update_label(self, value):
#         self.label.setText(f"Value: {value}")
# # ... app execution ...



# from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout
# import sys

# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         layout = QVBoxLayout(self)

#         # Create the QLineEdit input field
#         self.input_field = QLineEdit(self)
#         self.input_field.setPlaceholderText("Type something here...")
        
#         # Create a button to submit data
#         btn = QPushButton("Read Input", self)
#         btn.clicked.connect(self.handle_click)

#         layout.addWidget(self.input_field)
#         layout.addWidget(btn)

#     def handle_click(self):
#         # Read the text string from the field
#         user_input = self.input_field.text()
#         print(f"User entered: {user_input}")

# app = QApplication(sys.argv)
# window = MainWindow()
# window.show()
# sys.exit(app.exec())
