from core.logger import logger
from PySide6.QtCore import Qt, QRectF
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
        self.pan_start = None
        self.panning = False
        self.boundbox_start = None
        self.drawing = False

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
        super().resizeEvent(
            event
        )  # handle this later current bug is wheelevent freezes at maximum due to this

    def wheelEvent(self, event):
        current_scale = self.transform().m11()

        if event.angleDelta().y() > 0:
            if current_scale < 8.0:
                self.scale(1.2, 1.2)
        else:
            if current_scale > 0.1:
                self.scale(0.8, 0.8)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.MiddleButton:
            self.panning = True
            self.pan_start = event.position().toPoint()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            event.accept()
            return
        if event.button() == Qt.MouseButton.LeftButton:
            self.drawing = True
            self.boundbox_start = self.mapToScene(event.position().toPoint())
            self.setCursor(Qt.CursorShape.CrossCursor)
            event.accept()
            return

        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.panning and self.pan_start is not None:
            current_pos = event.position().toPoint()
            delta = current_pos - self.pan_start
            self.pan_start = current_pos
            self.horizontalScrollBar().setValue(
                self.horizontalScrollBar().value() - delta.x()
            )
            self.verticalScrollBar().setValue(
                self.verticalScrollBar().value() - delta.y()
            )
            event.accept()
            return
        if self.drawing and self.boundbox_start is not None:
            current_pos = self.mapToScene(event.position().toPoint())
            rect = QRectF(self.boundbox_start, current_pos).normalized()
            # logger.log(rect, "N")
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.MiddleButton:
            self.panning = False
            self.setCursor(Qt.CursorShape.ArrowCursor)
            event.accept()
            return
        if event.button() == Qt.MouseButton.LeftButton:
            self.drawing = False
            self.setCursor(Qt.CursorShape.ArrowCursor)
            event.accept()
            return

        super().mouseReleaseEvent(event)
