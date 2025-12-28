"""
Main entry point for the todo application.
"""
import sys
import os
# Add the src directory to the path to allow imports when run as a module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.todo_app.services.task_service import TaskService
from src.todo_app.cli.interface import CLIInterface


def main():
    """
    Main function to run the todo application.
    """
    print("Welcome to the Todo App!")
    print("Type 'help' for available commands or 'quit' to exit.")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    # Main REPL loop
    while True:
        try:
            # Display the prompt and get user input
            user_input = input("todo> ").strip()

            # Parse the command
            command, arguments = cli.parse_command(user_input)

            # Execute the command
            result = cli.execute_command(command, arguments)

            # Check if the command was quit
            if result == "quit_application":
                print("Goodbye!")
                break

            # Print the result
            print(result)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()