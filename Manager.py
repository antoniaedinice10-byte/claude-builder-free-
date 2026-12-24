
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

def choose_agent(task):
    task = task.lower()

    if any(word in task for word in ["site", "html", "página"]):
        return "criador_sites"

    if any(word in task for word in ["aplicativo", "app", "android"]):
        return "criador_apps"

    if any(word in task for word in ["jogo", "game", "minecraft"]):
        return "criador_jogos"

    if any(word in task for word in ["design", "logo", "imagem"]):
        return "designer"

    return "programador"

def plan_agents(task):
    primary = choose_agent(task)

    return {
        "main_agent": primary,
        "support_agents": ["programador", "designer"],
        "task": task
    }
