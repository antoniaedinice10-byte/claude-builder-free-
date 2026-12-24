
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP

app = FastMCP("Claude Builder Free")

WORKSPACE = Path(
    os.getenv("WORKSPACE_DIR", "./workspace")
).resolve()

WORKSPACE.mkdir(parents=True, exist_ok=True)


def safe_path(filename):
    path = (WORKSPACE / filename).resolve()

    if not path.is_relative_to(WORKSPACE):
        raise ValueError("Caminho não permitido")

    return path


@app.tool()
def hello():
    """Testa se o Claude Builder Free está funcionando."""
    return "Claude Builder Free está online!"


@app.tool()
def list_files():
    """Lista os arquivos do espaço de trabalho."""
    return [
        str(p.relative_to(WORKSPACE))
        for p in WORKSPACE.rglob("*")
        if p.is_file()
    ]


@app.tool()
def read_file(filename: str):
    """Lê um arquivo do espaço de trabalho."""
    path = safe_path(filename)

    if not path.is_file():
        return "Arquivo não encontrado."

    return path.read_text(encoding="utf-8")


@app.tool()
def write_file(filename: str, content: str):
    """Cria ou atualiza um arquivo do projeto."""
    path = safe_path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

    return f"Arquivo salvo: {filename}"


if __name__ == "__main__":
    app.run(transport="streamable-http")
