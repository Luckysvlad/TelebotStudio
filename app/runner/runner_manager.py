
import os, subprocess, threading, queue, tempfile, shutil, sys

class RunnerManager:
    def __init__(self, workdir):
        self.workdir=workdir; self.proc=None; self.q=queue.Queue(); self.tmpdir=None; self.reader_threads=[]
    def _reader(self, pipe):
        try:
            for line in iter(pipe.readline, b""):
                self.q.put(line.decode("utf-8", errors="ignore"))
        finally:
            pipe.close()
    def start(self, bot_dir):
        if self.proc: raise RuntimeError("Already running")
        self.tmpdir = tempfile.mkdtemp(prefix="tbstudio_")
        for f in ["bot.py","requirements.txt","Dockerfile","README.md"]:
            p = os.path.join(bot_dir, f)
            if os.path.exists(p): shutil.copy(p, os.path.join(self.tmpdir, f))
        cmd=[sys.executable,"-u","bot.py"]
        self.proc = subprocess.Popen(cmd, cwd=self.tmpdir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for pipe in (self.proc.stdout, self.proc.stderr):
            t = threading.Thread(target=self._reader, args=(pipe,), daemon=True); t.start(); self.reader_threads.append(t)
        return True
    def read_log(self):
        out=[]; 
        try:
            while True: out.append(self.q.get_nowait())
        except queue.Empty:
            pass
        return out
    def stop(self):
        if not self.proc: return
        self.proc.terminate()
        try: self.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.proc.kill(); self.proc.wait()
        self.proc=None
        if self.tmpdir and os.path.isdir(self.tmpdir): shutil.rmtree(self.tmpdir, ignore_errors=True); self.tmpdir=None
