import json
import os
from importlib.metadata import files

DATA_FILE = "list.json"

def load_list():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_list(lists):
    with open(DATA_FILE, "w") as f:
        json.dump(lists, f, indent=4)
