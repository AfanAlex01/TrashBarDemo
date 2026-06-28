import sys
import platform
from pathlib import Path
import shutil
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget

from send2trash import send2trash


def get_trash_max_size_bytes():
    """
    Универсальная функция определения максимального объема корзины в БАЙТАХ.
    1. Ищет ручной Custom Size в реестре Windows.
    2. Если кастомного размера нет, рассчитывает дефолтные 5% от диска.
    3. На Unix-системах (Linux/Mac) возвращает полный объем диска.
    """
    current_os = platform.system()

    if current_os == "Windows":
        import winreg
        import ctypes

        path_reg = r"Software\Microsoft\Windows\CurrentVersion\Explorer\BitBucket"
        custom_size_mb = None

        # ШАГ 1: Ищем кастомный размер в реестре Windows
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, path_reg) as key:
                # Проверяем общий глобальный параметр
                try:
                    custom_size_mb, _ = winreg.QueryValueEx(key, "MaxCapacity")
                    print(f"[ИИ-Логика] Найдено глобальное кастомное ограничение: {custom_size_mb} МБ")
                except FileNotFoundError:
                    # Если глобального нет, ищем в настройках конкретных дисков (папка Volume)
                    try:
                        with winreg.OpenKey(key, "Volume") as vol_key:
                            for i in range(winreg.QueryInfoKey(vol_key)):
                                sub_key_name = winreg.EnumKey(vol_key, i)
                                with winreg.OpenKey(vol_key, sub_key_name) as sub_key:
                                    try:
                                        custom_size_mb, _ = winreg.QueryValueEx(sub_key, "MaxCapacity")
                                        print(f"[ИИ-Логика] Найден Custom Size для диска: {custom_size_mb} МБ")
                                        break
                                    except FileNotFoundError:
                                        continue
                    except FileNotFoundError:
                        pass
        except Exception as e:
            print(f"[ИИ-Логика] Не удалось прочитать реестр: {e}")

        # ШАГ 2: Если кастомный размер НАЙДЕН, переводим его в байты
        if custom_size_mb is not None:
            return custom_size_mb * 1024 * 1024

        # ШАГ 3: Если кастомного размера НЕТ, вычисляем стандартные 5% от диска C:
        print("[ИИ-Логика] Custom Size не задан. Включаем авторасчет (5% от диска)...")
        try:
            total_bytes = ctypes.c_ulonglong()
            ctypes.windll.kernel32.GetDiskFreeSpaceExW(
                ctypes.c_wchar_p("C:\\"), None, ctypes.byref(total_bytes), None
            )
            return int(total_bytes.value * 0.05)
        except Exception:
            return int(shutil.disk_usage("C:").total * 0.05)

    # === БЛОК ДЛЯ LINUX / MACOS ===
    else:
        base_dir = Path.home() / ".local/share/Trash" if current_os == "Linux" else Path.home() / ".Trash"
        disk_info = shutil.disk_usage(base_dir if base_dir.exists() else Path.home())
        return disk_info.total


def format_size(bytes_value):
    """Преобразует байты в понятный текст (ГБ, МБ и т.д.)"""
    for unit in ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.2f} ТБ"


class DropZoneWidget(QLabel):
    def __init__(self):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Получаем и форматируем лимит корзины при старте программы
        max_trash_size = get_trash_max_size_bytes()
        self.formatted_limit = format_size(max_trash_size)

        # Выводим текст с лимитом на экран
        self.setText(f"Перетащите файлы сюда 📁\n\nМакс. объем корзины: {self.formatted_limit}")
        self.set_default_style()

        # Обязательно разрешаем виджету принимать события Drag and Drop
        self.setAcceptDrops(True)

    def set_default_style(self):
        """Возвращает стандартные стили для зоны сброса"""
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #aaa;
                border-radius: 10px;
                background-color: #fafafa;
                color: #555;
                font-size: 15px;
            }
        """)

    # Событие, когда мышь с файлом пересекает границы виджета
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            # Подсвечиваем зону синим при наведении
            self.setStyleSheet("""
                QLabel {
                    border: 3px dashed #3498db;
                    background-color: #ebf5fb;
                    color: #2980b9;
                    font-size: 15px;
                }
            """)
            event.acceptProposedAction()
        else:
            event.ignore()

    # Событие, когда мышь ушла из зоны виджета, так и не сбросив файл
    def dragLeaveEvent(self, event):
        self.set_default_style()
        event.accept()

    # Событие самого «отпускания» кнопки мыши (Drop)
    def dropEvent(self, event):
        # Подсвечиваем зеленым при успешном сбросе
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #2ecc71;
                background-color: #e8f8f5;
                color: #27ae60;
                font-size: 15px;
            }
        """)

        # Извлекаем пути к файлам из mimeData
        urls = event.mimeData().urls()
        file_paths = []
        current_os = platform.system()

        for url in urls:
            raw_path = url.toLocalFile()

            # КРОСС ПЛАТФОРМЕННАЯ ОЧИСТКА ПУТИ ДЛЯ НАДЕЖНОСТИ (Windows префиксы)
            if current_os == "Windows" and raw_path.startswith("\\\\?\\"):
                raw_path = raw_path.replace("\\\\?\\", "")

            clean_path = str(Path(raw_path).resolve())
            file_paths.append(clean_path)

        # Выводим результат в интерфейс и отправляем в корзину
        if file_paths:
            # Показываем только имена файлов (без длинных путей), чтобы текст влезал
            file_names = [Path(p).name for p in file_paths]
            result_text = "Файлы отправлены в корзину:\n" + "\n".join(file_names[:5])
            if len(file_names) > 5:
                result_text += f"\n... и еще {len(file_names) - 5} ф."

            # Дописываем снизу лимит корзины
            result_text += f"\n\nМакс. объем корзины: {self.formatted_limit}"
            self.setText(result_text)

            print("Удаляемые файлы:", file_paths) # Вывод в консоль

            # Безопасное удаление каждого файла через send2trash
            for file in file_paths:
                try:
                    send2trash(file)
                except Exception as e:
                    print(f"Не удалось отправить в корзину {file}. Ошибка: {e}")

        # Подтверждаем успешное завершение операции сброса
        event.acceptProposedAction()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Drag and Drop Files")
        self.resize(500, 350)

        # Главный контейнер
        main_layout = QVBoxLayout()
        self.drop_zone = DropZoneWidget()
        main_layout.addWidget(self.drop_zone)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
 