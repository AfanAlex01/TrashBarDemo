# from PySide6.QtCore import QSysInfo

# # Проверка через тип сборки ядра (currentCpuArchitecture) или макросы
# product_type = QSysInfo.productType()  # вернет 'windows', 'osx', 'ubuntu' и т.д.
# product_version = QSysInfo.productVersion() # вернет версию, например '11' или '10.16'

# print(f"Qt определил ОС как: {product_type} (версия {product_version})")

# if product_type == "windows":
#     print("Специфичный код для Windows")
# elif product_type == "osx":
#     print("Специфичный код для macOS")
 

import platform

# Получить простое название ОС (Windows, Linux, Darwin)
os_name = platform.system() 

# Получить подробную строку версии
os_version = platform.release()

print(f"ОС: {os_name}")
print(f"Версия/Релиз: {os_version}")

# Пример проверки
if os_name == "Windows":
    print("Это Windows")
elif os_name == "Darwin":
    print("Это macOS")
elif os_name == "Linux":
    print("Это Linux")

