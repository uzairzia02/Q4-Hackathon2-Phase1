"""
Task service for managing tasks in memory.
"""
from typing import List, Optional
from src.todo_app.models.task import Task


class TaskService:
    """
    Service class for managing tasks in memory.
    """

    def __init__(self):
        """
        Initialize the TaskService with an empty task list and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the service.

        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)

        Returns:
            Task: The newly created task with assigned ID

        Raises:
            ValueError: If title is empty or invalid
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title is required and must be a non-empty string")

        # Create task with the next available ID
        task = Task(task_id=self._next_id, title=title, description=description, completed=False)

        # Add task to the list
        self._tasks.append(task)

        # Increment the ID counter for the next task
        self._next_id += 1

        return task

    def list_tasks(self) -> List[Task]:
        """
        List all tasks in the service.

        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Task:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If task with the given ID does not exist
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} does not exist")

    def update_task(self, task_id: int, title: str, description: str = "") -> Task:
        """
        Update an existing task.

        Args:
            task_id (int): ID of the task to update
            title (str): New title for the task
            description (str): New description for the task

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task with the given ID does not exist or title is invalid
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title is required and must be a non-empty string")

        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                # Create a new task with updated information
                updated_task = Task(
                    task_id=task.id,
                    title=title,
                    description=description,
                    completed=task.completed  # Preserve completion status
                )

                # Replace the task in the list
                self._tasks[i] = updated_task
                return updated_task

        raise ValueError(f"Task with ID {task_id} does not exist")

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it did not exist

        Raises:
            ValueError: If task with the given ID does not exist
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True

        raise ValueError(f"Task with ID {task_id} does not exist")

    def toggle_complete(self, task_id: int, completed: bool) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to update
            completed (bool): New completion status

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task with the given ID does not exist
        """
        if not isinstance(completed, bool):
            raise ValueError("Task completion status must be a boolean")

        for task in self._tasks:
            if task.id == task_id:
                task.completed = completed
                return task

        raise ValueError(f"Task with ID {task_id} does not exist")

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            int: The next available task ID
        """
        return self._next_id