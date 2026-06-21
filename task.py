from datetime import datetime


class Task:
    def __init__(self, description, due_date):
        self._description = description
        self._due_date = due_date
        self._completed = False
        self._created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_description(self):
        return self._description

    def get_due_date(self):
        return self._due_date

    def is_completed(self):
        return self._completed

    def mark_complete(self):
        self._completed = True

    def to_dict(self):
        return {
            "description": self._description,
            "due_date": self._due_date,
            "completed": self._completed,
            "created_at": self._created_at,
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(data["description"], data["due_date"])
        task._completed = data["completed"]
        task._created_at = data["created_at"]
        return task

    def __str__(self):
        status = "✓" if self._completed else "✗"
        return f"[{status}] {self._description} (Due: {self._due_date})"
