from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFileDialog,
)

from annot8.widgets.image_canvas import ImageCanvas
from core.logger import logger
from PySide6.QtCore import Signal


class AnnotationWorkspace(QWidget):
    status_message = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.canvas = ImageCanvas()
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        top_bar = QWidget()
        top_bar.setFixedHeight(75)

        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(20, 10, 20, 10)

        title = QLabel("annot8")
        open_img_button = QPushButton("OPEN IMG")
        open_img_set_button = QPushButton("OPEN IMG SET")
        save_button = QPushButton("SAVE")
        settings_button = QPushButton("SETTINGS")
        open_img_button.clicked.connect(self.open_img)
        open_img_set_button.clicked.connect(self.open_img_set)

        top_layout.addWidget(title)
        top_layout.addStretch()
        top_layout.addWidget(open_img_button)
        top_layout.addWidget(open_img_set_button)
        top_layout.addWidget(save_button)
        top_layout.addWidget(settings_button)

        main_layout.addWidget(top_bar)
        main_layout.addWidget(self.canvas, 1)

    def open_img(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "", "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not file_path:
            return
        self.canvas.load_img(file_path)
        self.status_message.emit(file_path)
        logger.log(f"Image directory opened {file_path}", "N")

    def open_img_set(self):
        directory = QFileDialog.getExistingDirectory(self, "Open Image Set", "")
        if not directory:
            return
        self.status_message.emit(directory)
        logger.log(f"Image set directory opened : {directory}", "N")
