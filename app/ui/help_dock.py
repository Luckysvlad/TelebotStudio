
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

HELP_TEXT = '''<b>5 шагов:</b><br>
1) Добавьте блоки через «Мастер».<br>
2) Соедините стрелками: <b>Shift</b>=next (синяя), <b>Ctrl</b>=parent (зелёная).<br>
3) Настройте свойства справа (текст, команды, FSM, кнопки).<br>
4) Проверьте «Предпросмотр кода».<br>
5) Экспортируйте и запустите бота.'''

class HelpDock(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        v = QVBoxLayout(self)
        lab = QLabel(HELP_TEXT)
        lab.setTextFormat(lab.RichText)
        v.addWidget(lab)
