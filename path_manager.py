import sys
from pathlib import Path
import os

class PathManager:
    @staticmethod
    def set_project_dir(path: str):
        project_dir = Path(path).resolve()
        os.chdir(project_dir)
        if str(project_dir) not in sys.path:
            sys.path.append(str(project_dir))
        print("Текущая рабочая директория:", Path.cwd())
