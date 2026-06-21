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


def main():
    print("To-Do List Manager")
    print("==================")

if __name__ == "__main__":
    main()
