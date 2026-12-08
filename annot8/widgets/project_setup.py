from PySide6.QtWidgets import (
    QPushButton,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
)
from PySide6.QtGui import QIcon


class ProjectSetup(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_layout = QVBoxLayout(self)
        self.button_layout = QHBoxLayout()
        title = QLabel("Welcome to annot8")
        self.create_project_button = QPushButton("Create a Project")

        self.create_project_button.setIcon(
            QIcon("annot8/assets/icons/new_project_icon.svg")
        )
        self.create_project_button.setSizePolicy(
            QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed
        )

        self.open_project_button = QPushButton("Open an existing Project")
        self.create_project_button.setIcon(
            QIcon("annot8/assets/icons/new_project_icon.svg")
        )
        self.create_project_button.setSizePolicy(
            QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed
        )

        self.button_layout.addWidget(self.create_project_button)
        self.button_layout.addWidget(self.open_project_button)
        self.main_layout.addStretch()
        self.main_layout.addWidget(title)
        self.main_layout.addLayout(self.button_layout)
        self.main_layout.addStretch()
