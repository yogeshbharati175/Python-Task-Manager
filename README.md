# Python Task Manager CLI

A beginner-friendly command-line task manager built with Python. This project was created for the Swynex Python internship Task 1.

## Features

- Add tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Search tasks by keyword
- Save tasks between runs using a JSON file
- Validate user input and handle common errors

## Technologies

- Python 3
- JSON
- Python standard library (no external packages required)

## Project structure

```text
Python_Task_Manager/
│
├── main.py
├── tasks.json
├── README.md
├── .gitignore
└── task_manager/
    ├── __init__.py
    ├── cli.py
    ├── storage.py
    └── task_service.py
```

## Requirements

Install Python 3.10 or newer. No additional packages are required.

Check your Python installation:

```bash
python --version
```

## How to run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in VS Code.
4. Run:

```bash
python main.py
```

On some Windows systems, use:

```bash
py main.py
```

## Menu

```text
========== PYTHON TASK MANAGER ==========
1. Add a task
2. View all tasks
3. Mark task as completed
4. Delete a task
5. Search tasks
6. Exit
=========================================
```

Tasks are stored automatically in `tasks.json` in the project folder.

## Concepts demonstrated

- Functions: reusable operations are separated into functions.
- Modules: user interface, task operations and file storage are kept in separate modules.
- Validation: blank task titles, empty searches and invalid task IDs are rejected.
- Exception handling: invalid input and file/JSON errors are handled with `try`/`except`.
- File handling: JSON data is read and written using Python's `json` module.

## Suggested manual tests

1. Add a task with a normal title.
2. View the task list.
3. Mark an existing task as completed.
4. Search for a word in a task title.
5. Delete a task.
6. Try an empty task title.
7. Enter letters instead of a task ID.
8. Close and reopen the program to check that tasks are saved.

## Author

Add your name here before submitting the project.
