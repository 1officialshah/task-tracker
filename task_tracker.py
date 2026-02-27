import sys
import json
import os

TASKS_FILE = "tasks.json"
# -------------------------
# Utility Functions
# -------------------------

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []

    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


# -------------------------
# Core Features
# -------------------------

def add_task(description):
    tasks = load_tasks()

    task = {
        "description": description,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f'Added task: "{description}"')


def list_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else " "
        print(f"{i}. [{status}] {task['description']}")


def mark_done(task_number):
    tasks = load_tasks()

    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    tasks[task_number - 1]["done"] = True
    save_tasks(tasks)

    print(f'Task {task_number} marked as done.')


# -------------------------
# Command Line Interface
# -------------------------

def print_usage():
    print("Usage:")
    print("  python task_tracker.py add \"Task description\"")
    print("  python task_tracker.py list")
    print("  python task_tracker.py done <task_number>")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task description.")
            return
        description = " ".join(sys.argv[2:])
        add_task(description)

    elif command == "list":
        list_tasks()

    elif command == "done":
        if len(sys.argv) < 3:
            print("Please provide a task number.")
            return
        try:
            task_number = int(sys.argv[2])
            mark_done(task_number)
        except ValueError:
            print("Task number must be an integer.")

    else:
        print("Unknown command.")
        print_usage()


if __name__ == "__main__":
    main()
    