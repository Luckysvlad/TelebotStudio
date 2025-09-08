
import os, sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QAction, QFileDialog, QDockWidget, QTabWidget, QPlainTextEdit, QMessageBox)
from PyQt5.QtCore import QTimer
from .ui.help_dock import HelpDock
from .ui.properties_panel import PropertiesPanel
from .ui.new_block_wizard import NewBlockWizard
from .ui.canvas_view import CanvasView
from .editor.scene import CanvasScene
from .controllers.project_controller import ProjectController
from .runner.bot_runner import BotRunner

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle("TeleBotStudio")
        try:
            with open(os.path.join(os.path.dirname(__file__), "ui", "styles.qss"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception: pass
        self.ctrl = ProjectController(); self.ctrl.new(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))
        self.scene = CanvasScene(self.ctrl.project.blocks); self.view = CanvasView(self.scene, self); self.setCentralWidget(self.view)
        self.props = PropertiesPanel(self); self.props_dock = QDockWidget("Свойства", self); self.props_dock.setWidget(self.props); self.addDockWidget(2, self.props_dock)
        self.props.blockChanged.connect(self._on_block_changed)
        self.tabs = QTabWidget(self); self.log = QPlainTextEdit(self); self.log.setReadOnly(True); self.preview = QPlainTextEdit(self); self.preview.setReadOnly(True)
        self.tabs.addTab(self.log,"Лог"); self.tabs.addTab(self.preview,"Предпросмотр кода")
        self.console_dock = QDockWidget("Консоль", self); self.console_dock.setWidget(self.tabs); self.addDockWidget(8, self.console_dock)
        self.help = HelpDock(self); self.help_dock = QDockWidget("Подсказки", self); self.help_dock.setWidget(self.help); self.addDockWidget(1, self.help_dock)
        menubar = self.menuBar(); filem = menubar.addMenu("Файл"); runm = menubar.addMenu("Запуск")
        actNew = QAction("Новый", self); actNew.triggered.connect(self._new); filem.addAction(actNew)
        actOpen = QAction("Открыть...", self); actOpen.triggered.connect(self._open); filem.addAction(actOpen)
        actSave = QAction("Сохранить", self); actSave.triggered.connect(self._save); filem.addAction(actSave)
        actExport = QAction("Экспорт", self); actExport.triggered.connect(self._export); filem.addAction(actExport)
        actAdd = QAction("Добавить блок…", self); actAdd.triggered.connect(self._wizard); filem.addAction(actAdd)
        actRun = QAction("Запустить бота", self); actRun.triggered.connect(self._run_bot); runm.addAction(actRun)
        actStop = QAction("Остановить бота", self); actStop.triggered.connect(self._stop_bot); runm.addAction(actStop)
        self.runner = BotRunner(os.getcwd()); self.timer = QTimer(self); self.timer.timeout.connect(self._pump_log)
        self._refresh_preview()
    def _wizard(self):
        dlg = NewBlockWizard(self); dlg.createBlocks.connect(self._add_blocks); dlg.exec_()
    def _add_blocks(self, blocks):
        self.ctrl.project.blocks.extend(blocks); self.scene.blocks = self.ctrl.project.blocks; self.scene._refresh(); self._refresh_preview()
    def _on_block_changed(self, b):
        self.scene._refresh(); self._refresh_preview()
    def _refresh_preview(self):
        try:
            from .generator.builder import render_bot_code
            tpl_dir = os.path.join(os.path.dirname(__file__), "generator", "templates")
            code = render_bot_code(self.ctrl.project.blocks, tpl_dir); self.preview.setPlainText(code)
        except Exception as e:
            self.preview.setPlainText(f"# Ошибка генерации: {e}")
    def _new(self):
        self.ctrl.new(self.ctrl.root_dir); self.scene.blocks=self.ctrl.project.blocks; self.scene._refresh(); self._refresh_preview()
    def _open(self):
        path, _ = QFileDialog.getOpenFileName(self, "Открыть проект", "", "Project (*.json)")
        if path: self.ctrl.open(path); self.scene.blocks=self.ctrl.project.blocks; self.scene._refresh(); self._refresh_preview()
    def _save(self):
        if not self.ctrl.project.path:
            path, _ = QFileDialog.getSaveFileName(self, "Сохранить проект", "project.json", "Project (*.json)")
            if not path: return
        else: path = self.ctrl.project.path
        self.ctrl.save(path)
    def _export(self):
        try:
            outdir, zpath = self.ctrl.export(); QMessageBox.information(self, "Экспорт", f"Сгенерировано: {outdir}\nZIP: {zpath}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка экспорта", str(e))
    def _run_bot(self):
        outdir = os.path.join(self.ctrl.root_dir, "generated_bot")
        if not os.path.isdir(outdir): 
            QMessageBox.warning(self, "Нет бота", "Сначала выполните Экспорт"); return
        try:
            self.runner.start(outdir); self.timer.start(200); self.log.appendPlainText("Bot started...")
        except Exception as e:
            self.log.appendPlainText(f"Start error: {e}")
    def _stop_bot(self):
        self.runner.stop(); self.timer.stop(); self.log.appendPlainText("Bot stopped.")
    def _pump_log(self):
        for line in self.runner.read_log(): self.log.appendPlainText(line.rstrip())

def main():
    app = QApplication(sys.argv); w = MainWindow(); w.resize(1200,800); w.show(); sys.exit(app.exec_())
if __name__ == "__main__":
    main()
