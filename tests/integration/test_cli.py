"""
Integration tests for the CLI interface.
"""
import unittest
from src.todo_app.services.task_service import TaskService
from src.todo_app.cli.interface import CLIInterface


class TestCLIInterface(unittest.TestCase):
    """
    Integration tests for the CLIInterface class.
    """

    def setUp(self):
        """
        Set up a fresh TaskService and CLIInterface for each test.
        """
        self.task_service = TaskService()
        self.cli = CLIInterface(self.task_service)

    def test_parse_command_add(self):
        """
        Test parsing the add command.
        """
        command, args = self.cli.parse_command('add "Test Title" "Test Description"')
        self.assertEqual(command, "add")
        self.assertEqual(args, ["Test Title", "Test Description"])

    def test_parse_command_list(self):
        """
        Test parsing the list command.
        """
        command, args = self.cli.parse_command('list')
        self.assertEqual(command, "list")
        self.assertEqual(args, [])

    def test_parse_command_update(self):
        """
        Test parsing the update command.
        """
        command, args = self.cli.parse_command('update 1 "New Title" "New Description"')
        self.assertEqual(command, "update")
        self.assertEqual(args, ["1", "New Title", "New Description"])

    def test_execute_add_command(self):
        """
        Test executing the add command.
        """
        result = self.cli.execute_command("add", ["Test Title", "Test Description"])
        self.assertIn("Task 1 added:", result)
        self.assertIn("Test Title", result)
        self.assertIn("Test Description", result)

        # Verify the task was actually added
        tasks = self.task_service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Title")
        self.assertEqual(tasks[0].description, "Test Description")

    def test_execute_list_command_empty(self):
        """
        Test executing the list command with no tasks.
        """
        result = self.cli.execute_command("list", [])
        self.assertEqual(result, "No tasks found.")

    def test_execute_list_command_with_tasks(self):
        """
        Test executing the list command with tasks.
        """
        self.task_service.add_task("Task 1", "Description 1")
        self.task_service.add_task("Task 2", "Description 2")

        result = self.cli.execute_command("list", [])
        self.assertIn("Task 1", result)
        self.assertIn("Task 2", result)
        self.assertIn("Description 1", result)
        self.assertIn("Description 2", result)
        self.assertIn("1.", result)
        self.assertIn("2.", result)

    def test_execute_update_command(self):
        """
        Test executing the update command.
        """
        # Add a task first
        self.task_service.add_task("Old Title", "Old Description")

        # Update the task
        result = self.cli.execute_command("update", ["1", "New Title", "New Description"])
        self.assertIn("Task 1 updated:", result)
        self.assertIn("New Title", result)
        self.assertIn("New Description", result)

        # Verify the task was actually updated
        task = self.task_service.get_task(1)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "New Description")

    def test_execute_delete_command(self):
        """
        Test executing the delete command.
        """
        # Add tasks first
        self.task_service.add_task("Task 1")
        self.task_service.add_task("Task 2")

        # Delete the first task
        result = self.cli.execute_command("delete", ["1"])
        self.assertIn("Task 1 deleted successfully", result)

        # Verify the task was deleted and only one remains
        tasks = self.task_service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 2)

    def test_execute_complete_command(self):
        """
        Test executing the complete command.
        """
        # Add a task first
        self.task_service.add_task("Test Task")

        # Mark as complete
        result = self.cli.execute_command("complete", ["1"])
        self.assertIn("Task 1 marked as completed:", result)
        self.assertIn("Test Task", result)

        # Verify the task was marked as complete
        task = self.task_service.get_task(1)
        self.assertTrue(task.completed)

    def test_execute_incomplete_command(self):
        """
        Test executing the incomplete command.
        """
        # Add a task first
        self.task_service.add_task("Test Task")
        # Mark as complete
        self.task_service.toggle_complete(1, True)

        # Mark as incomplete
        result = self.cli.execute_command("incomplete", ["1"])
        self.assertIn("Task 1 marked as incomplete:", result)
        self.assertIn("Test Task", result)

        # Verify the task was marked as incomplete
        task = self.task_service.get_task(1)
        self.assertFalse(task.completed)

    def test_execute_help_command(self):
        """
        Test executing the help command.
        """
        result = self.cli.execute_command("help", [])
        self.assertIn("Available commands:", result)
        self.assertIn("add", result)
        self.assertIn("list", result)
        self.assertIn("update", result)
        self.assertIn("delete", result)

    def test_execute_unknown_command(self):
        """
        Test executing an unknown command.
        """
        result = self.cli.execute_command("unknown", [])
        self.assertIn("Error: Unknown command 'unknown'", result)
        self.assertIn("help", result)

    def test_execute_command_with_error(self):
        """
        Test executing a command that results in an error.
        """
        result = self.cli.execute_command("delete", ["999"])
        self.assertIn("Error:", result)
        self.assertIn("does not exist", result)

    def test_end_to_end_workflow(self):
        """
        Test a complete workflow from add to complete to delete.
        """
        # Add a task
        result = self.cli.execute_command("add", ["Buy groceries", "Milk and bread"])
        self.assertIn("Task 1 added:", result)
        self.assertIn("Buy groceries", result)

        # List tasks
        result = self.cli.execute_command("list", [])
        self.assertIn("1.", result)
        self.assertIn("Buy groceries", result)
        self.assertIn("Milk and bread", result)

        # Complete the task
        result = self.cli.execute_command("complete", ["1"])
        self.assertIn("Task 1 marked as completed:", result)

        # List tasks again to see the completion status
        result = self.cli.execute_command("list", [])
        self.assertIn("[DONE]", result)

        # Update the task
        result = self.cli.execute_command("update", ["1", "Buy groceries updated", "Milk, bread, and eggs"])
        self.assertIn("Task 1 updated:", result)

        # Delete the task
        result = self.cli.execute_command("delete", ["1"])
        self.assertIn("Task 1 deleted successfully", result)

        # Verify the task is gone
        result = self.cli.execute_command("list", [])
        self.assertEqual(result, "No tasks found.")