
from PyQt5.QtWidgets import QGraphicsRectItem, QGraphicsTextItem
from PyQt5.QtGui import QBrush, QPen, QColor
from PyQt5.QtCore import QRectF

class BlockItem(QGraphicsRectItem):
    def __init__(self, block: dict):
        super().__init__(QRectF(0,0,160,80))
        self.block = block
        self.setFlags(self.ItemIsMovable | self.ItemIsSelectable)
        self.setBrush(QBrush(QColor("#233"))); self.setPen(QPen(QColor("#4af"), 1.5))
        self.label = QGraphicsTextItem(self._title(), self); self.label.setDefaultTextColor(QColor("#eee"))
        self.setPos(block.get("pos_x",0), block.get("pos_y",0))
    def _title(self):
        k = self.block.get("kind",""); t = self.block.get("text","") or self.block.get("command","") or self.block.get("callback_data","") or ""
        return f"{self.block.get('id','')}\n[{k}] {t[:14]}"
    def sync(self):
        self.label.setPlainText(self._title())
        p = self.pos(); self.block["pos_x"] = int(p.x()); self.block["pos_y"] = int(p.y())
