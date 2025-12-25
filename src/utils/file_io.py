import os
from pathlib import Path

def read_file(file_path: str) -> str:
    # reads a file and returns its content
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        raise Exception(f"error reading file {file_path}: {e}")

def save_file(content: str, file_path: str):
    # saves content to a file. creates dirs if needed
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"saved file to {file_path}")
    except Exception as e:
        raise Exception(f"error saving file {file_path}: {e}")
