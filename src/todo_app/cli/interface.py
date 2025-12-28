"""
CLI interface for the todo application.
"""
import re
from typing import List, Tuple, Optional
from src.todo_app.services.task_service import TaskService


class CLIInterface:
    """
    Command Line Interface for the todo application.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the CLI interface.

        Args:
            task_service (TaskService): The task service to use for operations
        """
        self.task_service = task_service

    def parse_command(self, user_input: str) -> Tuple[str, List[str]]:
        """
        Parse user input into command and arguments.

        Args:
            user_input (str): Raw user input

        Returns:
            Tuple[str, List[str]]: Command and list of arguments
        """
        user_input = user_input.strip()

        if not user_input:
            return "", []

        # Split the input into command and arguments
        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()

        # Parse arguments if they exist
        arguments = []
        if len(parts) > 1:
            arguments = self._parse_arguments(parts[1])

        return command, arguments

    def _parse_arguments(self, arg_string: str) -> List[str]:
        """
        Parse arguments from a string, handling quoted strings.

        Args:
            arg_string (str): String containing arguments

        Returns:
            List[str]: List of parsed arguments
        """
        # Regular expression to match quoted strings or unquoted words
        pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
        matches = re.findall(pattern, arg_string)

        # Each match is a tuple of (double_quoted, single_quoted, unquoted)
        args = []
        for match in matches:
            # Take the non-empty part of the tuple
            arg = next((part for part in match if part), "")
            args.append(arg)

        return args

    def execute_command(self, command: str, arguments: List[str]) -> str:
        """
        Execute a command with its arguments.

        Args:
            command (str): The command to execute
            arguments (List[str]): Arguments for the command

        Returns:
            str: Result of the command execution
        """
        try:
            if command == "add":
                return self._handle_add(arguments)
            elif command in ["list", "view"]:
                return self._handle_list()
            elif command == "update":
                return self._handle_update(arguments)
            elif command == "delete":
                return self._handle_delete(arguments)
            elif command == "complete":
                return self._handle_complete(arguments, True)
            elif command == "incomplete":
                return self._handle_complete(arguments, False)
            elif command == "help":
                return self._handle_help()
            elif command in ["quit", "exit"]:
                return self._handle_quit()
            else:
                return f"Error: Unknown command '{command}'. Type 'help' for available commands."
        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    def _handle_add(self, arguments: List[str]) -> str:
        """
        Handle the 'add' command.

        Args:
            arguments (List[str]): Arguments for the add command

        Returns:
            str: Result of the add operation
        """
        if len(arguments) < 1:
            return "Error: Missing title. Usage: add \"Task Title\" [\"Optional Description\"]"

        title = arguments[0]
        description = arguments[1] if len(arguments) > 1 else ""

        task = self.task_service.add_task(title, description)
        status = "[DONE]" if task.completed else "[TODO]"
        return f"Task {task.id} added: {status} {task.title} - {task.description}"

    def _handle_list(self) -> str:
        """
        Handle the 'list' or 'view' command.

        Returns:
            str: Result of the list operation
        """
        tasks = self.task_service.list_tasks()

        if not tasks:
            return "No tasks found."

        result_lines = []
        for task in tasks:
            status = "[DONE]" if task.completed else "[TODO]"
            if task.description:
                result_lines.append(f"{task.id}. {status} {task.title} - {task.description}")
            else:
                result_lines.append(f"{task.id}. {status} {task.title}")

        return "\n".join(result_lines)

    def _handle_update(self, arguments: List[str]) -> str:
        """
        Handle the 'update' command.

        Args:
            arguments (List[str]): Arguments for the update command

        Returns:
            str: Result of the update operation
        """
        if len(arguments) < 2:
            return "Error: Missing ID or title. Usage: update <id> \"New Title\" [\"New Description\"]"

        try:
            task_id = int(arguments[0])
        except ValueError:
            return f"Error: Task ID must be a number"

        title = arguments[1]
        description = arguments[2] if len(arguments) > 2 else ""

        task = self.task_service.update_task(task_id, title, description)
        status = "[DONE]" if task.completed else "[TODO]"
        return f"Task {task.id} updated: {status} {task.title} - {task.description}"

    def _handle_delete(self, arguments: List[str]) -> str:
        """
        Handle the 'delete' command.

        Args:
            arguments (List[str]): Arguments for the delete command

        Returns:
            str: Result of the delete operation
        """
        if len(arguments) < 1:
            return "Error: Missing task ID. Usage: delete <id>"

        try:
            task_id = int(arguments[0])
        except ValueError:
            return f"Error: Task ID must be a number"

        deleted = self.task_service.delete_task(task_id)
        if deleted:
            return f"Task {task_id} deleted successfully"
        else:
            return f"Error: Task with ID {task_id} does not exist"

    def _handle_complete(self, arguments: List[str], completed: bool) -> str:
        """
        Handle the 'complete' or 'incomplete' command.

        Args:
            arguments (List[str]): Arguments for the complete command
            completed (bool): Whether to mark as complete or incomplete

        Returns:
            str: Result of the complete operation
        """
        if len(arguments) < 1:
            return f"Error: Missing task ID. Usage: {'complete' if completed else 'incomplete'} <id>"

        try:
            task_id = int(arguments[0])
        except ValueError:
            return f"Error: Task ID must be a number"

        task = self.task_service.toggle_complete(task_id, completed)
        status = "[DONE]" if task.completed else "[TODO]"
        action = "completed" if task.completed else "incomplete"
        return f"Task {task.id} marked as {action}: {status} {task.title}"

    def _handle_help(self) -> str:
        """
        Handle the 'help' command.

        Returns:
            str: Help text with available commands
        """
        help_text = """
Available commands:
  add "Title" ["Description"]     - Add a new task
  list or view                   - List all tasks
  update <id> "Title" ["Description"] - Update a task
  delete <id>                    - Delete a task
  complete <id>                  - Mark task as complete
  incomplete <id>                - Mark task as incomplete
  help                           - Show this help message
  quit or exit                   - Exit the application
        """.strip()
        return help_text

    def _handle_quit(self) -> str:
        """
        Handle the 'quit' or 'exit' command.

        Returns:
            str: Quit message
        """
        return "quit_application"  # Special return value to indicate quit