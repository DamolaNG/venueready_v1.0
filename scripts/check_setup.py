"""Tell you whether this Mac is ready for the course.

Run it from the venueready_v1.0 folder, with Python switched on:

    python scripts/check_setup.py
"""

import json
import sys
import urllib.request
from importlib.util import find_spec
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
COURSE = PROJECT.parent
ENVIRONMENT = COURSE / ".venv"
WEIGHTS = COURSE / "LLMs-from-scratch/ch05/01_main-chapter-code/gpt2/124M"

MODELS = ("llama3.2:3b", "qwen2.5:7b", "nomic-embed-text")
PACKAGES = (
    "chromadb", "fastapi", "jupyterlab", "numpy", "ollama", "pydantic", "pypdf", "pytest",
    "rank_bm25", "sklearn", "streamlit", "tiktoken", "torch", "uvicorn", "venueready",
)
RUN_SETUP = "run ./scripts/setup.sh"


def document_names():
    """Read the expected PDF names from scripts/sources.txt."""
    lines = (PROJECT / "scripts/sources.txt").read_text(encoding="utf-8").splitlines()
    return [line.split("|")[0].strip() for line in lines if line.strip() and not line.startswith("#")]


def models_missing_from(installed):
    """Ollama adds ':latest' to names without a version, so accept both spellings."""
    return [name for name in MODELS if not {name, f"{name}:latest"} & set(installed)]


def ollama_models():
    """Return the installed model names, or None if Ollama is not running."""
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=5) as reply:
            return [model["name"] for model in json.load(reply)["models"]]
    except (OSError, ValueError, KeyError):
        return None


def run_checks():
    """Return a list of (what we checked, what is wrong, how to fix it). No problem means an empty string."""
    version = ".".join(str(number) for number in sys.version_info[:2])
    packages = [name for name in PACKAGES if find_spec(name) is None]
    documents = [name for name in document_names() if not (PROJECT / "data/raw" / name).is_file()]
    installed = ollama_models()
    if installed is None:
        model_problem, model_fix = "Ollama is not running", "open the Ollama app, or run: brew services start ollama"
    else:
        missing = models_missing_from(installed)
        model_problem = f"missing {', '.join(missing)}" if missing else ""
        model_fix = " && ".join(f"ollama pull {name}" for name in missing)
    return [
        ("Python 3.12", "" if version == "3.12" else f"found {version}", RUN_SETUP),
        (
            "Python environment is switched on",
            "" if Path(sys.prefix).resolve() == ENVIRONMENT.resolve() else "it is off",
            f"run: source {ENVIRONMENT}/bin/activate",
        ),
        ("Python packages", f"missing {', '.join(packages)}" if packages else "", RUN_SETUP),
        ("Ollama and its three models", model_problem, model_fix),
        ("GPT-2 weights", "" if (WEIGHTS / "model.ckpt.index").is_file() else "not downloaded", RUN_SETUP),
        ("Official documents", f"missing {', '.join(documents)}" if documents else "", RUN_SETUP),
    ]


def main():
    problems = 0
    for name, problem, fix in run_checks():
        if problem:
            problems += 1
            print(f"FAIL  {name}: {problem}\n      fix: {fix}")
        else:
            print(f"OK    {name}")
    if problems:
        print(f"\n{problems} to fix. Start with the first one.")
        return 1
    print("\nAll checks passed. You're ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
