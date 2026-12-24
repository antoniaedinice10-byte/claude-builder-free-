
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Claude Builder Free")

WORKSPACE = Path("workspace").resolve()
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
    return [str(p.relative_to(WORKSPACE)) for p in WORKSPACE.rglob("*") if p.is_file()]

@mcp.tool()
def read_file(filename: str):
    return safe_path(filename).read_text(encoding="utf-8")

@mcp.tool()
def write_file(filename: str, content: str):
    path = safe_path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "Arquivo criado com sucesso!"

app = mcp.streamable_http_app()
