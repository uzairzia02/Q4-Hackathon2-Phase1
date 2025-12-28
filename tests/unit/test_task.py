"""
Unit tests for the Task model.
"""
import unittest
from src.todo_app.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """

    def test_task_creation_valid(self):
        """
        Test creating a valid task.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

    def test_task_creation_defaults(self):
        """
        Test creating a task with default values.
        """
        task = Task(task_id=1, title="Test Task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_task_creation_completed_true(self):
        """
        Test creating a task with completed=True.
        """
        task = Task(task_id=1, title="Test Task", completed=True)
        self.assertTrue(task.completed)

    def test_task_creation_invalid_id_negative(self):
        """
        Test creating a task with a negative ID.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=-1, title="Test Task")
        self.assertIn("Task ID must be a positive integer", str(context.exception))

    def test_task_creation_invalid_id_zero(self):
        """
        Test creating a task with ID zero.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=0, title="Test Task")
        self.assertIn("Task ID must be a positive integer", str(context.exception))

    def test_task_creation_invalid_id_not_int(self):
        """
        Test creating a task with non-integer ID.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id="invalid", title="Test Task")
        self.assertIn("Task ID must be a positive integer", str(context.exception))

    def test_task_creation_invalid_title_empty(self):
        """
        Test creating a task with empty title.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, title="")
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_task_creation_invalid_title_whitespace_only(self):
        """
        Test creating a task with whitespace-only title.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, title="   ")
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_task_creation_invalid_title_none(self):
        """
        Test creating a task with None title.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, title=None)
        self.assertIn("Task title is required and must be a non-empty string", str(context.exception))

    def test_task_creation_invalid_description_not_string(self):
        """
        Test creating a task with non-string description.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, title="Test Task", description=123)
        self.assertIn("Task description must be a string", str(context.exception))

    def test_task_creation_invalid_completed_not_bool(self):
        """
        Test creating a task with non-boolean completed status.
        """
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, title="Test Task", completed="true")
        self.assertIn("Task completion status must be a boolean", str(context.exception))

    def test_task_to_dict(self):
        """
        Test converting a task to dictionary.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        expected_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }
        self.assertEqual(task.to_dict(), expected_dict)

    def test_task_from_dict(self):
        """
        Test creating a task from dictionary.
        """
        data = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }
        task = Task.from_dict(data)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertTrue(task.completed)

    def test_task_repr(self):
        """
        Test the string representation of a task.
        """
        task = Task(task_id=1, title="Test Task", completed=False)
        expected = "Task(id=1, title='Test Task', description='', completed=False) [TODO]"
        self.assertEqual(repr(task), expected)

        task_completed = Task(task_id=1, title="Test Task", completed=True)
        expected_completed = "Task(id=1, title='Test Task', description='', completed=True) [DONE]"
        self.assertEqual(repr(task_completed), expected_completed)

    def test_task_equality(self):
        """
        Test task equality comparison.
        """
        task1 = Task(task_id=1, title="Test Task", description="Description", completed=False)
        task2 = Task(task_id=1, title="Test Task", description="Description", completed=False)
        self.assertEqual(task1, task2)

    def test_task_inequality_different_id(self):
        """
        Test task inequality with different IDs.
        """
        task1 = Task(task_id=1, title="Test Task", completed=False)
        task2 = Task(task_id=2, title="Test Task", completed=False)
        self.assertNotEqual(task1, task2)

    def test_task_inequality_different_title(self):
        """
        Test task inequality with different titles.
        """
        task1 = Task(task_id=1, title="Test Task 1", completed=False)
        task2 = Task(task_id=1, title="Test Task 2", completed=False)
        self.assertNotEqual(task1, task2)

    def test_task_inequality_different_description(self):
        """
        Test task inequality with different descriptions.
        """
        task1 = Task(task_id=1, title="Test Task", description="Desc 1", completed=False)
        task2 = Task(task_id=1, title="Test Task", description="Desc 2", completed=False)
        self.assertNotEqual(task1, task2)

    def test_task_inequality_different_completed(self):
        """
        Test task inequality with different completion status.
        """
        task1 = Task(task_id=1, title="Test Task", completed=False)
        task2 = Task(task_id=1, title="Test Task", completed=True)
        self.assertNotEqual(task1, task2)

    def test_task_inequality_with_non_task(self):
        """
        Test task inequality with non-Task object.
        """
        task = Task(task_id=1, title="Test Task", completed=False)
        self.assertNotEqual(task, "not a task")
        self.assertNotEqual(task, 42)
        self.assertNotEqual(task, None)