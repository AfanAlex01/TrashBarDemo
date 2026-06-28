import sys
import platform
from pathlib import Path
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget

from send2trash import send2trash


class UniversalDropZone(QLabel):
    def __init__(self):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Информационная строка с автоопределением текущей ОС
        self.current_os = platform.system()
        self.setText(f"Перетащите файлы сюда 📁\nРежим: {self.current_os}")

        # Начальный стиль виджета
        self.set_default_style()

        # Разрешаем принимать Drag and Drop
        self.setAcceptDrops(True)

        # Таймер для плавной анимации возврата цвета
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.set_default_style)

    def set_default_style(self):
        """Исходный нейтральный стиль зоны сброса"""
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #7f8c8d;
                border-radius: 12px;
                background-color: #f8f9fa;
                color: #2c3e50;
                font-size: 15px;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)

    def dragEnterEvent(self, event):
        """Событие наведения мыши с файлом на виджет"""
        if event.mimeData().hasUrls():
            # Анимация: меняем цвет на синий при наведении (фокус)
            self.setStyleSheet("""
                QLabel {
                    border: 3px dashed #3498db;
                    border-radius: 12px;
                    background-color: #ebf5fb;
                    color: #2980b9;
                    font-size: 15px;
                    font-weight: bold;
                }
            """)
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        """Событие, если пользователь передумал и увёл мышь из зоны"""
        self.set_default_style()
        event.accept()

    def dropEvent(self, event):
        """Событие отпускания кнопки мыши (сброс файлов)"""
        # Останавливаем таймер анимации, если он работал от предыдущего сброса
        self.animation_timer.stop()

        # Анимация: вспышка зеленым цветом (успешный перехват)
        self.setStyleSheet("""
            QLabel {
                border: 3px solid #2ecc71;
                border-radius: 12px;
                background-color: #e8f8f5;
                color: #27ae60;
                font-size: 15px;
                font-weight: bold;
            }
        """)

        urls = event.mimeData().urls()
        file_paths = []

        for url in urls:
            raw_path = url.toLocalFile()

            # 1. Специфичная очистка для Windows (убираем префикс длинных путей)
            if self.current_os == "Windows" and raw_path.startswith("\\\\?\\"):
                raw_path = raw_path.replace("\\\\?\\", "")

            # 2. Универсальная нормализация слэшей под текущую ОС через pathlib
            clean_path = str(Path(raw_path).resolve())
            file_paths.append(clean_path)

        if file_paths:
            # Отправляем файлы в корзину ОС
            for file in file_paths:
                try:
                    send2trash(file)
                    print(f"[{self.current_os}] Отправлено в корзину: {file}")
                except Exception as e:
                    print(f"Ошибка удаления файла {file}: {e}")

            # Выводим отчет на экран
            result_text = f"Успешно удалено объектов: {len(file_paths)} 🗑️\n"
            result_text += "\n".join([Path(p).name for p in file_paths[:5]]) # Показываем первые 5 имен
            if len(file_paths) > 5:
                result_text += f"\n... и еще {len(file_paths) - 5} файлов"

            self.setText(result_text)

        # Завершаем операцию drag and drop в системе
        event.acceptProposedAction()

        # Запускаем таймер: через 1.5 секунды стиль плавно вернется к стандартному
        self.animation_timer.start(1500)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Универсальный Шреддер (PySide6)")
        self.resize(500, 350)

        main_layout = QVBoxLayout()
        self.drop_zone = UniversalDropZone()
        main_layout.addWidget(self.drop_zone)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
 