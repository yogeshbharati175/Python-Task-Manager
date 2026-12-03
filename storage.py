"""Load and save tasks using JSON."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "tasks.json"


def load_tasks():
    """Return saved tasks, or an empty list if no data file exists yet."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("The task data must be a JSON list.")
        return data
    except json.JSONDecodeError as error:
        raise ValueError("tasks.json contains invalid JSON. Please repair or remove it.") from error
    except OSError as error:
        raise OSError(f"Could not read task data: {error}") from error


def save_tasks(tasks):
    """Save all tasks to the JSON data file."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
    except OSError as error:
        raise OSError(f"Could not save task data: {error}") from error
