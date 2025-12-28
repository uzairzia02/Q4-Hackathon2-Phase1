"""
Unit tests for the TaskService.
"""
import unittest
from src.todo_app.services.task_service import TaskService
from src.todo_app.models.task import Task


class TestTaskService(unittest.TestCase):
    """
    Unit tests for the TaskService class.
    """

    def test_initialization(self):
        """
        Test that TaskService initializes with empty tasks and ID counter at 1.
        """
        service = TaskService()
        self.assertEqual(service.list_tasks(), [])
        self.assertEqual(service.get_next_id(), 1)

    def test_add_task_success(self):
        """
        Test adding a task successfully.
        """
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

        tasks = service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0], task)

    def test_add_task_multiple(self):
        """
        Test adding multiple tasks with auto-incremented IDs.
        """
        service = TaskService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

        tasks = service.list_tasks()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_add_task_invalid_title_empty(self):
        """
        Test adding a task with empty title.
        """
        service = TaskService()
        with self.assertRaises(ValueError) as context:
            service.add_task("")
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_add_task_invalid_title_whitespace_only(self):
        """
        Test adding a task with whitespace-only title.
        """
        service = TaskService()
        with self.assertRaises(ValueError) as context:
            service.add_task("   ")
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_add_task_with_description_only(self):
        """
        Test adding a task with only a title (no description).
        """
        service = TaskService()
        task = service.add_task("Test Task")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_list_tasks_empty(self):
        """
        Test listing tasks when there are no tasks.
        """
        service = TaskService()
        tasks = service.list_tasks()
        self.assertEqual(tasks, [])

    def test_list_tasks_returns_copy(self):
        """
        Test that list_tasks returns a copy of the internal list.
        """
        service = TaskService()
        service.add_task("Test Task")

        tasks1 = service.list_tasks()
        tasks2 = service.list_tasks()

        # Modifying one list shouldn't affect the other
        tasks1.append("dummy")
        self.assertEqual(len(tasks2), 1)

    def test_get_task_success(self):
        """
        Test getting a task by ID.
        """
        service = TaskService()
        original_task = service.add_task("Test Task", "Test Description")

        retrieved_task = service.get_task(1)
        self.assertEqual(retrieved_task, original_task)

    def test_get_task_not_found(self):
        """
        Test getting a task that doesn't exist.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.get_task(999)
        self.assertIn("Task with ID 999 does not exist", str(context.exception))

    def test_update_task_success(self):
        """
        Test updating a task successfully.
        """
        service = TaskService()
        original_task = service.add_task("Old Title", "Old Description")

        updated_task = service.update_task(1, "New Title", "New Description")

        self.assertEqual(updated_task.id, 1)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
        self.assertFalse(updated_task.completed)  # Completion status should be preserved

        # Verify the task in the service is updated
        retrieved_task = service.get_task(1)
        self.assertEqual(retrieved_task, updated_task)

    def test_update_task_preserves_completion_status(self):
        """
        Test that updating a task preserves its completion status.
        """
        service = TaskService()
        original_task = service.add_task("Test Task")
        # Mark as complete
        service.toggle_complete(1, True)

        # Update the task
        updated_task = service.update_task(1, "Updated Title")

        self.assertTrue(updated_task.completed)  # Completion status should be preserved

    def test_update_task_invalid_id(self):
        """
        Test updating a task that doesn't exist.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.update_task(999, "New Title")
        self.assertIn("Task with ID 999 does not exist", str(context.exception))

    def test_update_task_invalid_title(self):
        """
        Test updating a task with invalid title.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.update_task(1, "")
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_delete_task_success(self):
        """
        Test deleting a task successfully.
        """
        service = TaskService()
        service.add_task("Test Task 1")
        service.add_task("Test Task 2")

        result = service.delete_task(1)
        self.assertTrue(result)

        tasks = service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 2)

    def test_delete_task_not_found(self):
        """
        Test deleting a task that doesn't exist.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.delete_task(999)
        self.assertIn("Task with ID 999 does not exist", str(context.exception))

    def test_toggle_complete_success(self):
        """
        Test toggling a task's completion status.
        """
        service = TaskService()
        service.add_task("Test Task")

        # Initially incomplete
        task = service.get_task(1)
        self.assertFalse(task.completed)

        # Mark as complete
        completed_task = service.toggle_complete(1, True)
        self.assertTrue(completed_task.completed)

        # Verify in service
        retrieved_task = service.get_task(1)
        self.assertTrue(retrieved_task.completed)

        # Mark as incomplete
        incomplete_task = service.toggle_complete(1, False)
        self.assertFalse(incomplete_task.completed)

        # Verify in service
        retrieved_task = service.get_task(1)
        self.assertFalse(retrieved_task.completed)

    def test_toggle_complete_invalid_id(self):
        """
        Test toggling completion status for a task that doesn't exist.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.toggle_complete(999, True)
        self.assertIn("Task with ID 999 does not exist", str(context.exception))

    def test_toggle_complete_invalid_status(self):
        """
        Test toggling completion status with invalid status.
        """
        service = TaskService()
        service.add_task("Test Task")

        with self.assertRaises(ValueError) as context:
            service.toggle_complete(1, "invalid")
        self.assertIn("Task completion status must be a boolean", str(context.exception))

    def test_get_next_id(self):
        """
        Test getting the next available ID.
        """
        service = TaskService()
        self.assertEqual(service.get_next_id(), 1)

        service.add_task("Task 1")
        self.assertEqual(service.get_next_id(), 2)

        service.add_task("Task 2")
        self.assertEqual(service.get_next_id(), 3)