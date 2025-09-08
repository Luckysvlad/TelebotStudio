
import json, os
class Project:
    def __init__(self, path=None):
        self.path=path; self.blocks=[]
    def to_dict(self): return {"blocks": self.blocks}
    def save(self, path=None):
        p = path or self.path; assert p, "Path required"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p,"w",encoding="utf-8") as f: json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)
        self.path=p
    @staticmethod
    def load(path):
        with open(path,"r",encoding="utf-8") as f: data=json.load(f)
        pr=Project(path); pr.blocks=data.get("blocks",[]); return pr
