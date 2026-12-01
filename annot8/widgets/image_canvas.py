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
        self.img = None
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)

    def load_img(self, path):
        pixmap = QPixmap(path)
        if pixmap.isNull():
            logger.log("Loading Image failed", "E")
            return
        self.graphics_scene.clear()
        self.img = self.graphics_scene.addPixmap(pixmap)
        self.graphics_scene.setSceneRect(self.img.boundingRect())
        self.fitInView(self.img, Qt.AspectRatioMode.KeepAspectRatio)

    def resizeEvent(self, event):
        super().resizeEvent(event)

    def wheelEvent(self, event):
        current_scale = self.transform().m11()

        if event.angleDelta().y() > 0:
            if current_scale < 5.0:
                self.scale(1.2, 1.2)
        else:
            if current_scale > 0.1:
                self.scale(0.8, 0.8)
