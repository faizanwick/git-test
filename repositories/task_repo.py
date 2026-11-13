import json
from pathlib import Path

from cores.config import settings

class TaskRepository:
    def __init__(self, fpath : Path | None = None):
        self.fpath = Path(fpath or settings.DATA_FILE)

    def load_data(self):
        with open(self.fpath, "r") as f:
            return json.load(f)

    def save_data(self, data):
        with open(self.fpath, "w") as f:
            json.dump(data, f, indent=4)