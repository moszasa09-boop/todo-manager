"""
To-Do List Manager
A simple CLI application to manage tasks with due dates and completion status.
"""
from task import Task


tasks = []


def add_task():
    description = input("Task description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return
    due_date = input("Due date (YYYY-MM-DD): ").strip()
    if not due_date:
        print("Due date cannot be empty.")
        return
    tasks.append(Task(description, due_date))
    print(f"Task '{description}' added.")


def mark_task_complete():
    view_tasks()
    if not tasks:
        return
    try:
        idx = int(input("Enter task number to mark complete: ")) - 1
        if 0 <= idx < len(tasks):
            tasks[idx].mark_complete()
            print(f"Task '{tasks[idx].get_description()}' marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        idx = int(input("Enter task number to delete: ")) - 1
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            print(f"Task '{removed.get_description()}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def view_tasks(filter_status=None):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks, 1):
        if filter_status == "pending" and task.is_completed():
            continue
        if filter_status == "done" and not task.is_completed():
            continue
        print(f"{i}. {task}")


def main():
    print("To-Do List Manager")
    print("==================")

if __name__ == "__main__":
    main()
