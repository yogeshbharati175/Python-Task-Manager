"""Command-line user interface."""
from task_manager.storage import load_tasks, save_tasks
from task_manager.task_service import (
    add_task, complete_task, delete_task, search_tasks
)


def display_tasks(tasks):
    """Print tasks in a readable format."""
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n" + "-" * 66)
    print(f"{'ID':<5} {'STATUS':<13} {'TASK':<30} {'CREATED':<16}")
    print("-" * 66)
    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f"{task['id']:<5} {status:<13} {task['title'][:29]:<30} {task['created_at']:<16}")
    print("-" * 66)


def get_task_id():
    """Read and validate a positive integer task ID."""
    raw_value = input("Enter task ID: ").strip()
    try:
        task_id = int(raw_value)
    except ValueError as error:
        raise ValueError("Please enter a whole number for the task ID.") from error
    if task_id <= 0:
        raise ValueError("Task ID must be greater than zero.")
    return task_id


def run():
    """Run the application menu."""
    try:
        tasks = load_tasks()
    except (OSError, ValueError) as error:
        print(f"\nData loading error: {error}")
        print("The application will start with an empty task list.")
        tasks = []

    while True:
        print("\n========== PYTHON TASK MANAGER ==========")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark task as completed")
        print("4. Delete a task")
        print("5. Search tasks")
        print("6. Exit")
        print("=========================================")

        choice = input("Choose an option (1-6): ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                task = add_task(tasks, title)
                save_tasks(tasks)
                print(f"Task #{task['id']} added successfully.")

            elif choice == "2":
                display_tasks(tasks)

            elif choice == "3":
                display_tasks(tasks)
                task = complete_task(tasks, get_task_id())
                save_tasks(tasks)
                print(f"'{task['title']}' marked as completed.")

            elif choice == "4":
                display_tasks(tasks)
                task = delete_task(tasks, get_task_id())
                save_tasks(tasks)
                print(f"'{task['title']}' deleted successfully.")

            elif choice == "5":
                keyword = input("Enter a word to search: ")
                results = search_tasks(tasks, keyword)
                display_tasks(results)

            elif choice == "6":
                print("Thank you for using Python Task Manager. Goodbye!")
                break

            else:
                print("Invalid choice. Please select a number from 1 to 6.")

        except ValueError as error:
            print(f"Input error: {error}")
        except OSError as error:
            print(f"File error: {error}")
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            break
