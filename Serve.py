
from pathlib import Path
from mcp.server.fastmcp import FastMCP

from manager import (
    show_agents,
    show_config,
    choose_agent,
    plan_agents
)

mcp = FastMCP("Claude Builder Free")

WORKSPACE = Path("workspace").resolve()
SKILLS_FOLDER = Path("skills").resolve()

WORKSPACE.mkdir(exist_ok=True)

def safe_path(filename):
    path = (WORKSPACE / filename).resolve()

    if not path.is_relative_to(WORKSPACE):
        raise ValueError("Caminho não permitido")

    return path

@mcp.tool()
def hello():
    return "Claude Builder Free está funcionando!"

@mcp.tool()
def list_files():
    return [
        str(p.relative_to(WORKSPACE))
        for p in WORKSPACE.rglob("*")
        if p.is_file()
    ]

@mcp.tool()
def read_file(filename: str):
    return safe_path(filename).read_text(encoding="utf-8")

@mcp.tool()
def write_file(filename: str, content: str):
    path = safe_path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "Arquivo criado com sucesso!"

@mcp.tool()
def get_available_agents():
    return show_agents()

@mcp.tool()
def get_project_config():
    return show_config()

@mcp.tool()
def read_skill(skill_name: str):
    if not skill_name.replace("_", "").isalnum():
        return "Nome de Skill inválido."

    skill_path = (SKILLS_FOLDER / f"{skill_name}.md").resolve()

    if not skill_path.is_relative_to(SKILLS_FOLDER):
        return "Skill inválida."

    if not skill_path.is_file():
        return "Skill não encontrada."

    return skill_path.read_text(encoding="utf-8")

@mcp.tool()
def list_skills():
    return [
        file.stem
        for file in SKILLS_FOLDER.glob("*.md")
        if file.is_file()
    ]

@mcp.tool()
def select_agent(task: str):
    agent = choose_agent(task)

    return {
        "agent": agent,
        "instructions": read_skill(agent)
    }

@mcp.tool()
def create_agent_plan(task: str):
    return plan_agents(task)

app = mcp.streamable_http_app()



    
