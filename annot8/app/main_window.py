from annot8.widgets import annotation_workspace
from annot8.widgets import project_setup
from core.logger import logger
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QStackedWidget,
)
from widgets.image_canvas import ImageCanvas
from widgets.project_setup import ProjectSetup
from widgets.annotation_workspace import AnnotationWorkspace


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.showMaximized()
        self.setWindowTitle("annot8")
        self.stack = QStackedWidget()
        self.project_setup = ProjectSetup()
        self.annotation_workspace = AnnotationWorkspace()
        self.stack.addWidget(self.project_setup)
        self.stack.addWidget(self.annotation_workspace)
        self.setCentralWidget(self.stack)
        self.statusBar().showMessage("No image loaded")
        self.annotation_workspace.status_message.connect(self.statusBar().showMessage)
