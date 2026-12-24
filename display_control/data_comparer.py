import sys
import os
from pathlib import Path

# Adds the project_root to sys.path so it can access other directories for imports.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from api_calling import requester

def compare_diff(data_to_compare):

    with open("required_files/last_shown.json", "r", encoding="utf-8") as file:
        last_data = file.read().strip()

    if data_to_compare != last_data:
        return True
    else:
        return False