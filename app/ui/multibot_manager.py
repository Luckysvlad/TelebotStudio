
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QListWidget, QPushButton, QHBoxLayout
from PyQt5.QtCore import pyqtSignal

class MultibotManager(QWidget):
    runBot = pyqtSignal(str)
    stopBot = pyqtSignal(str)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.list = QListWidget()
        self.btnRun = QPushButton("Запустить выбранный")
        self.btnStop = QPushButton("Остановить выбранный")
        self.btnRun.clicked.connect(self._run)
        self.btnStop.clicked.connect(self._stop)
        v = QVBoxLayout(self)
        v.addWidget(self.list)
        h = QHBoxLayout(); h.addWidget(self.btnRun); h.addWidget(self.btnStop)
        v.addLayout(h)
    def load_projects(self, projects):
        self.list.clear(); self.list.addItems(projects or [])
    def _run(self):
        it = self.list.currentItem()
        if it: self.runBot.emit(it.text())
    def _stop(self):
        it = self.list.currentItem()
        if it: self.stopBot.emit(it.text())
