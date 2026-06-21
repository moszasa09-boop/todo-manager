# To-Do List Manager

A command-line To-Do List application built with Python, featuring task management with due dates and completion tracking.

## Project Description

This application allows users to manage their daily tasks through a simple text-based menu. Tasks are saved to a JSON file so data persists between sessions.

## How to Run

```bash
python main.py
```

Requirements: Python 3.6+

## Features

- Add tasks with description and due date
- View all tasks / filter by pending or completed
- Mark tasks as complete
- Delete tasks
- Data is automatically saved to `tasks.json`

## Example Input / Output

```
========= To-Do List Manager =========
1. Add task
2. View all tasks
3. View pending tasks
4. View completed tasks
5. Mark task as complete
6. Delete task
7. Exit
======================================
Choose an option (1-7): 1
Task description: Buy groceries
Due date (YYYY-MM-DD): 2026-06-25
Task 'Buy groceries' added.

Choose an option (1-7): 2
1. [✗] Buy groceries (Due: 2026-06-25)
```

## Project Structure

```
todo-manager/
├── main.py       # Main application logic and menu
├── task.py       # Task class (OOP)
├── tasks.json    # Data storage (auto-generated)
└── README.md
```

## Git Usage

### Branching Strategy

- **main** – stable production branch
- **feature/file-handling** – developed `save_tasks()` and `load_tasks()` functions separately, then merged into main

### Commit History Summary

| Commit | Message |
|--------|---------|
| 1 | Initialize project with main.py |
| 2 | Add Task class with attributes and methods |
| 3 | Implement add_task function |
| 4 | Implement view_tasks function with status filter |
| 5 | Implement mark_task_complete and delete_task functions |
| 6 | Implement save_tasks and load_tasks to JSON *(feature branch)* |
| 7 | Merge feature/file-handling into main |
| 8 | Add interactive menu loop with all options |
| 9 | Add date format validation in add_task |
| 10 | Add README.md |
