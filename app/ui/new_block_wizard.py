
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QComboBox, QPushButton, QSpinBox, QLabel
from PyQt5.QtCore import pyqtSignal
import uuid

class NewBlockWizard(QDialog):
    createBlocks = pyqtSignal(list)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Мастер блоков")
        v = QVBoxLayout(self)
        self.combo = QComboBox(); self.combo.addItems(["Команда → Сообщение","Сообщение + N Reply‑кнопок","Сообщение + Inline‑кнопка","Ожидание ввода (текст/фото/файл)"])
        self.spin = QSpinBox(); self.spin.setRange(1,10); self.spin.setValue(2)
        self.btn = QPushButton("Создать")
        v.addWidget(self.combo); v.addWidget(QLabel("N кнопок:")); v.addWidget(self.spin); v.addWidget(self.btn)
        self.btn.clicked.connect(self._on_ok)
    def _id(self): return uuid.uuid4().hex[:8]
    def _on_ok(self):
        t = self.combo.currentText(); out = []
        if t.startswith("Команда"):
            cid=self._id(); mid=self._id()
            out.append({"id":cid,"kind":"command","command":"start","next_id":mid})
            out.append({"id":mid,"kind":"bot_message","text":"Привет 🙂","parent_id":""})
        elif t.startswith("Сообщение + N Reply"):
            mid=self._id(); out.append({"id":mid,"kind":"bot_message","text":"Выберите:","parent_id":""})
            for i in range(self.spin.value()):
                bid=self._id(); nxt=self._id()
                out.append({"id":bid,"kind":"reply_button","parent_id":mid,"text":f"Кнопка {i+1} ▶️","next_id":nxt})
                out.append({"id":nxt,"kind":"bot_message","text":f"Вы нажали {i+1}","parent_id":""})
        elif t.startswith("Сообщение + Inline"):
            mid=self._id(); btn=self._id(); nxt=self._id()
            out.append({"id":mid,"kind":"bot_message","text":"Подробнее?","parent_id":""})
            out.append({"id":btn,"kind":"inline_button","parent_id":mid,"text":"Подробнее","callback_data":"more","next_id":nxt})
            out.append({"id":nxt,"kind":"bot_message","text":"Детали...","parent_id":""})
        else:
            inp=self._id(); nxt=self._id()
            out.append({"id":inp,"kind":"user_text","text":"Введите имя","var_name":"name","fsm_state":"await_name","next_id":nxt})
            out.append({"id":nxt,"kind":"bot_message","text":"Принято, {{name}}!","parent_id":""})
        self.createBlocks.emit(out); self.accept()
