import json
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parents[2] / "applicationconfig.json"

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

config = load_config()
