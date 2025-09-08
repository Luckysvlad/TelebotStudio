
from PyQt5.QtWidgets import QGraphicsPathItem
from PyQt5.QtGui import QPen, QColor, QPainterPath
class Connection(QGraphicsPathItem):
    def __init__(self, a, b, kind="next"):
        super().__init__(); self.a=a; self.b=b; self.kind=kind
        color = QColor("#4af") if kind=="next" else QColor("#4f4")
        self.setPen(QPen(color,2.0)); self.update_path()
    def update_path(self):
        ap = self.a.sceneBoundingRect().center(); bp = self.b.sceneBoundingRect().center()
        path = QPainterPath(ap); mid = (ap+bp)*0.5; path.quadTo(mid, bp); self.setPath(path)
