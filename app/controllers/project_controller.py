
import os
from ..models.project import Project
from ..generator.builder import export_all

class ProjectController:
    def __init__(self):
        self.project = Project(); self.root_dir=None
    def new(self, root_dir): self.root_dir=root_dir; self.project=Project()
    def open(self, path):
        self.project = Project.load(path); self.root_dir = os.path.dirname(path)
    def save(self, path=None):
        if path is None and self.project.path is None:
            path = os.path.join(self.root_dir or ".", "project.json")
        self.project.save(path)
    def export(self):
        assert self.root_dir, "Project root not set"
        return export_all(self.root_dir, self.project.blocks)
