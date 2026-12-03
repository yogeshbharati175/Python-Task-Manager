"""Business logic for creating, listing, completing, deleting and searching tasks."""
from datetime import datetime


def add_task(tasks, title):
    """Add a task and return it."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty.")

    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {
        "id": next_id,
        "title": clean_title,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    """Find a task by ID or raise ValueError."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"No task found with ID {task_id}.")


def complete_task(tasks, task_id):
    """Mark a task as completed."""
    task = find_task(tasks, task_id)
    task["completed"] = True
    return task


def delete_task(tasks, task_id):
    """Delete a task by ID."""
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def search_tasks(tasks, keyword):
    """Return tasks whose titles contain the keyword (case-insensitive)."""
    clean_keyword = keyword.strip().lower()
    if not clean_keyword:
        raise ValueError("Search keyword cannot be empty.")
    return [task for task in tasks if clean_keyword in task["title"].lower()]
