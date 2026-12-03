# utils/file_reader.py
from pathlib import Path

def scan_python_files(target_dir: str) -> list[Path]:
    path = Path(target_dir)
    if not path.exists():
        raise FileNotFoundError(f"Directory '{target_dir}' does not exist.")

    ignored_dirs = {".git", "__pycache__", "venv", ".venv", "env"}
    python_files = [
        f for f in path.rglob("*.py")
        if not any(part in ignored_dirs for part in f.parts)
    ]
    return python_files

def read_file_content(file_path: Path) -> str:
    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        # Fallback reading strategy
        return file_path.read_text(encoding="latin-1")