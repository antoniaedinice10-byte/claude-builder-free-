import json
from pathlib import Path

CONFIG = Path("config.json")
AGENTS = Path("agents.json")

def get_agents():
    with AGENTS.open(encoding="utf-8") as file:
        return json.load(file)["agents"]

def get_config():
    with CONFIG.open(encoding="utf-8") as file:
        return json.load(file)

def show_agents():
    return get_agents()

def show_config():
    return get_config()
