# # Ищем корень проекта TrashCan из контекста папки scripts
# current_path = Path(__file__).resolve()
# project_root = None
# for parent in current_path.parents:
#     if parent.name.lower() == "trashcan":
#         project_root = parent
#         break

# if not project_root:
#     project_root = current_path.parent.parent

# # Добавляем правильный корень в пути поиска Python
# if str(project_root) not in sys.path:
#     sys.path.insert(0, str(project_root))


# # Ищем корень проекта TrashCan из контекста папки scripts
# current_path = Path(__file__).resolve()
# project_root = None
# for parent in current_path.parents:
#     if parent.name.lower() == "trashcan":
#         project_root = parent
#         break

# if not project_root:
#     project_root = current_path.parent.parent

# # Добавляем правильный корень в пути поиска Python
# if str(project_root) not in sys.path:
#     sys.path.insert(0, str(project_root))
    
    # def mousePressEvent(self, event):
    #     super().mousePressEvent(event)

    #     if event.button() == Qt.LeftButton:
    #         self.updateget()


    # def mouseDoubleClickEvent(self, event):
    #     super().mouseDoubleClickEvent(event)
        
    #     if event.button() == Qt.LeftButton:
    #         subprocess.Popen([sys.executable, "resourses/SettingsWindow.py"])