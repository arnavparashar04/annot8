from PySide6.QtWidgets import QWidget, QPushButton, QLabel


class CreateProjectPage(QWidget):
    def __init__(self, parent=None):
        self.create_project_button = QPushButton("CREATE PROEJCT")
        self.cancel_button = QPushButton("CANCEL")
        super().__init__(parent)
