import sys
import os
import json
from pathlib import Path

# Adds the project_root to sys.path so it can access other directories for imports.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

def compare_diff(data_to_compare):

    with open(project_root / "required_files" / "last_shown.json", "r", encoding="utf-8") as file:
        last_data = json.load(file)

    if (project_root / "required_files" / "last_shown.json").exists() and (project_root / "required_files" / "last_shown.json").stat().st_size == 0:
        print("The file is completely empty for now...")
        last_data = json.load("")
    else:

        if data_to_compare != last_data:
            return True
        else:
            return False