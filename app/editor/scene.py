
from PyQt5.QtWidgets import QGraphicsScene
from PyQt5.QtCore import Qt
from .block_item import BlockItem
from .connection import Connection

class CanvasScene(QGraphicsScene):
    def __init__(self, blocks: list, parent=None):
        super().__init__(parent); self.blocks=blocks; self.items_by_id={}; self.connections=[]; self.drag_mode=None; self._refresh()
    def _refresh(self):
        self.clear(); self.items_by_id.clear()
        for b in self.blocks:
            it = BlockItem(b); self.addItem(it); self.items_by_id[b.get("id")] = it
        for b in self.blocks:
            if b.get("next_id") and b["next_id"] in self.items_by_id and b.get("id") in self.items_by_id:
                self.addItem(Connection(self.items_by_id[b["id"]], self.items_by_id[b["next_id"]], "next"))
            if b.get("parent_id") and b.get("id") in self.items_by_id and b["parent_id"] in self.items_by_id:
                self.addItem(Connection(self.items_by_id[b["parent_id"]], self.items_by_id[b["id"]], "parent"))
    def keyPressEvent(self, e):
        self.drag_mode = "next" if (e.modifiers() & Qt.ShiftModifier) else ("parent" if (e.modifiers() & Qt.ControlModifier) else None)
        super().keyPressEvent(e)
    def keyReleaseEvent(self, e):
        self.drag_mode = None; super().keyReleaseEvent(e)
    def mouseReleaseEvent(self, e):
        sel=[i for i in self.selectedItems() if isinstance(i, BlockItem)]
        if self.drag_mode and len(sel)==2:
            a,b = sel
            if self.drag_mode=="next": a.block["next_id"]=b.block.get("id","")
            else: b.block["parent_id"]=a.block.get("id","")
            for it in sel: it.sync()
            self._refresh()
        super().mouseReleaseEvent(e)
