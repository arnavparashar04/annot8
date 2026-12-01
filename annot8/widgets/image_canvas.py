from core.logger import logger
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView


class ImageCanvas(QGraphicsView):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.graphics_scene = QGraphicsScene(self)
        self.setScene(self.graphics_scene)
        self.setStyleSheet("background-color: #1e1e1e;")
        self.setDragMode(QGraphicsView.DragMode.NoDrag)

    def load_img(self, path):
        pixmap = QPixmap(path)
        if pixmap.isNull():
            logger.log("Loading Image failed", "E")
            return
        self.graphics_scene.clear()
        img = self.graphics_scene.addPixmap(pixmap)
        self.graphics_scene.setSceneRect(img.boundingRect())
        self.fitInView(img, Qt.AspectRatioMode.KeepAspectRatio)
