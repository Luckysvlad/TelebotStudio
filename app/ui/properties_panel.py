
from PyQt5.QtWidgets import QWidget, QFormLayout, QLineEdit, QCheckBox, QSpinBox, QComboBox, QPushButton
from PyQt5.QtCore import pyqtSignal
from .emoji_picker import EmojiPicker

class PropertiesPanel(QWidget):
    blockChanged = pyqtSignal(dict)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current = None
        self.form = QFormLayout(self)
        self.ed_id = QLineEdit(); self.form.addRow("id", self.ed_id)
        self.cb_kind = QComboBox(); self.cb_kind.addItems(["command","bot_message","reply_button","inline_button","webapp_button","user_text","user_photo","user_file"]); self.form.addRow("kind", self.cb_kind)
        self.ed_text = QLineEdit(); self.form.addRow("text", self.ed_text)
        self.btnEmoji = QPushButton("😊"); self.form.addRow(self.btnEmoji)
        self.ed_command = QLineEdit(); self.form.addRow("command", self.ed_command)
        self.ed_callback = QLineEdit(); self.form.addRow("callback_data", self.ed_callback)
        self.ed_webapp = QLineEdit(); self.form.addRow("webapp_url", self.ed_webapp)
        self.ed_var = QLineEdit(); self.form.addRow("var_name", self.ed_var)
        self.ed_fsm = QLineEdit(); self.form.addRow("fsm_state", self.ed_fsm)
        self.ed_parent = QLineEdit(); self.form.addRow("parent_id", self.ed_parent)
        self.ed_next = QLineEdit(); self.form.addRow("next_id", self.ed_next)
        self.ed_x = QSpinBox(); self.ed_y = QSpinBox(); self.form.addRow("pos_x", self.ed_x); self.form.addRow("pos_y", self.ed_y)
        self.cb_auto = QCheckBox("Автопоказ next"); self.form.addRow(self.cb_auto)

        def emit_change():
            if self.current is None: return
            self.current.update({
                "id": self.ed_id.text(),
                "kind": self.cb_kind.currentText(),
                "text": self.ed_text.text(),
                "command": self.ed_command.text(),
                "callback_data": self.ed_callback.text(),
                "webapp_url": self.ed_webapp.text(),
                "var_name": self.ed_var.text(),
                "fsm_state": self.ed_fsm.text(),
                "parent_id": self.ed_parent.text(),
                "next_id": self.ed_next.text(),
                "pos_x": int(self.ed_x.value()),
                "pos_y": int(self.ed_y.value()),
                "auto_next": self.cb_auto.isChecked(),
            })
            self.blockChanged.emit(self.current)

        for w in [self.ed_id, self.ed_text, self.ed_command, self.ed_callback, self.ed_webapp, self.ed_var, self.ed_fsm, self.ed_parent, self.ed_next]:
            w.editingFinished.connect(emit_change)
        self.cb_kind.currentTextChanged.connect(emit_change)
        self.ed_x.valueChanged.connect(emit_change)
        self.ed_y.valueChanged.connect(emit_change)
        self.cb_auto.stateChanged.connect(emit_change)

        def pick_emoji():
            dlg = EmojiPicker(self)
            dlg.emojiSelected.connect(lambda e: self._insert_emoji(e))
            dlg.show()
        self.btnEmoji.clicked.connect(pick_emoji)

    def _insert_emoji(self, e):
        t = self.ed_text.text() or ""
        self.ed_text.setText(t+e)
        self.blockChanged.emit(self.current or {})

    def set_block(self, b):
        self.current = b or {}
        self.ed_id.setText(self.current.get("id",""))
        self.cb_kind.setCurrentText(self.current.get("kind","bot_message"))
        self.ed_text.setText(self.current.get("text",""))
        self.ed_command.setText(self.current.get("command",""))
        self.ed_callback.setText(self.current.get("callback_data",""))
        self.ed_webapp.setText(self.current.get("webapp_url",""))
        self.ed_var.setText(self.current.get("var_name",""))
        self.ed_fsm.setText(self.current.get("fsm_state",""))
        self.ed_parent.setText(self.current.get("parent_id",""))
        self.ed_next.setText(self.current.get("next_id",""))
        self.ed_x.setValue(int(self.current.get("pos_x",0) or 0))
        self.ed_y.setValue(int(self.current.get("pos_y",0) or 0))
        self.cb_auto.setChecked(bool(self.current.get("auto_next", False)))
