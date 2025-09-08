
from PyQt5.QtWidgets import QWidget, QGridLayout, QPushButton, QSizePolicy, QScrollArea, QVBoxLayout
from PyQt5.QtCore import pyqtSignal

COMMON_EMOJI = ["🙂","😀","😅","😂","😊","😍","🤔","👍","👎","🔥","💡","✅","❌","➡️","⬅️","⭐","💬","📎","🖼️","📁","🏁"]

class EmojiPicker(QWidget):
    emojiSelected = pyqtSignal(str)
    def __init__(self, parent=None, emojis=None):
        super().__init__(parent)
        self.setWindowTitle("Выбор эмодзи")
        layout = QVBoxLayout(self)
        scroll = QScrollArea(self)
        content = QWidget()
        grid = QGridLayout(content)
        for i, e in enumerate(emojis or COMMON_EMOJI):
            btn = QPushButton(e)
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            btn.clicked.connect(lambda _, x=e: self.emojiSelected.emit(x))
            grid.addWidget(btn, i//8, i%8)
        scroll.setWidgetResizable(True)
        scroll.setWidget(content)
        layout.addWidget(scroll)
