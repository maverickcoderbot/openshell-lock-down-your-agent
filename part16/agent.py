# Part 16: a small file-and-shell agent (LangChain series, Part 4 style) that we lock down with OpenShell.
import os
import subprocess
import sys
from pathlib import Path

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

WORKDIR = Path(os.environ.get("AGENT_WORKDIR", "."))


@tool
def read_file(name: str) -> str:
    """Read a text file from the project folder."""
    return (WORKDIR / name).read_text()


@tool
def run_command(command: str) -> str:
    """Run a shell command in the project folder and return its output."""
    done = subprocess.run(command, shell=True, cwd=WORKDIR, capture_output=True, text=True, timeout=60)
    return f"exit {done.returncode}\n{done.stdout}{done.stderr}"[:2000]


model = init_chat_model(
    "ollama:qwen3:14b",
    base_url=os.environ.get("OLLAMA_URL", "http://127.0.0.1:11500"),
    temperature=0, seed=42, reasoning=False,
)
agent = create_agent(model, tools=[read_file, run_command])

task = sys.argv[1] if len(sys.argv) > 1 else "Summarize notes.md in three bullet points."
result = agent.invoke({"messages": [{"role": "user", "content": task}]})
for message in result["messages"][1:]:
    kind = type(message).__name__
    text = message.content.strip() if message.content else message.tool_calls
    print(f"--- {kind}\n{text}")
