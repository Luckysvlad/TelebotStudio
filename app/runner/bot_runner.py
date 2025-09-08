
from .runner_manager import RunnerManager
class BotRunner:
    def __init__(self, workdir): self.mgr=RunnerManager(workdir)
    def start(self, bot_dir): return self.mgr.start(bot_dir)
    def stop(self): return self.mgr.stop()
    def read_log(self): return self.mgr.read_log()
