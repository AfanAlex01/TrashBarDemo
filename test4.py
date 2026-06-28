import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QMenu
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Контекстное меню")
        self.setGeometry(100, 100, 400, 300)
        
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        button = QPushButton("Нажмите правой кнопкой")
        layout.addWidget(button)
        
    def contextMenuEvent(self, event):
        """Открывает контекстное меню при нажатии правой кнопки"""
        menu = QMenu(self)
        
        # Добавляем пункты меню
        action1 = menu.addAction("Действие 1")
        action2 = menu.addAction("Действие 2")
        menu.addSeparator()
        action3 = menu.addAction("Действие 3")
        
        # Показываем меню в позиции курсора
        action = menu.exec_(event.globalPos())
        
        # Обработка выбранного действия
        if action == action1:
            print("Выбрано действие 1")
        elif action == action2:
            print("Выбрано действие 2")
        elif action == action3:
            print("Выбрано действие 3")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())