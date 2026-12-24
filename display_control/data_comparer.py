import sys
import os
import json
from pathlib import Path

# Adds the project_root to sys.path so it can access other directories for imports.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

file_path = project_root / "required_files" / "last_shown.json"

def compare_diff(data_to_compare):
    # Load the file, if there is any issue leave it to edit the file
    try:
        with file_path.open("r", encoding="utf-8") as file:
            last_data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        print("The file does not exist, is empty or includes invalid JSON")
        return True

    
    # Compare the data
    return data_to_compare != last_data