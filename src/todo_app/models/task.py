"""
Task data model for the todo application.
"""
from typing import Dict, Any


class Task:
    """
    Represents a task in the todo application.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task (required)
        description (str): Description of the task (optional)
        completed (bool): Completion status of the task
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str): Description of the task (optional)
            completed (bool): Completion status of the task (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title is required and must be a non-empty string")

        if not isinstance(description, str):
            raise ValueError("Task description must be a string")

        if not isinstance(completed, bool):
            raise ValueError("Task completion status must be a boolean")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task instance to a dictionary representation.

        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """
        Create a Task instance from a dictionary representation.

        Args:
            data (Dict[str, Any]): Dictionary representation of a task

        Returns:
            Task: Task instance created from the dictionary
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )

    def __repr__(self) -> str:
        """
        String representation of the Task instance.

        Returns:
            str: String representation of the task
        """
        status = "DONE" if self.completed else "TODO"
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed}) [{status}]"

    def __eq__(self, other) -> bool:
        """
        Check equality between two Task instances.

        Args:
            other: Another object to compare with

        Returns:
            bool: True if both tasks are equal, False otherwise
        """
        if not isinstance(other, Task):
            return False
        return (
            self.id == other.id
            and self.title == other.title
            and self.description == other.description
            and self.completed == other.completed
        )