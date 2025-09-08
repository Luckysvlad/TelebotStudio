
from PyQt5.QtWidgets import QGraphicsView
class CanvasView(QGraphicsView):
    def wheelEvent(self, event):
        factor = 1.15 if event.angleDelta().y()>0 else 1/1.15
        self.scale(factor, factor)
