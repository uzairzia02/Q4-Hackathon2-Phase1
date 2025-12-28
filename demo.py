"""
Demo script to showcase the todo app functionality.
"""
import sys
import os

# Set the console to use UTF-8 encoding to handle Unicode characters
if sys.platform.startswith('win'):
    os.system('chcp 65001 > nul')  # Set code page to UTF-8, suppress output

# Set environment to use UTF-8
os.environ['PYTHONIOENCODING'] = 'utf-8'

from src.todo_app.services.task_service import TaskService
from src.todo_app.cli.interface import CLIInterface

def demo():
    print("=== Todo App Demo ===")

    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli = CLIInterface(task_service)

    print("\n1. Adding tasks:")
    result = cli.execute_command("add", ["Buy groceries", "Milk, bread, eggs"])
    # Replace Unicode characters for Windows compatibility
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    result = cli.execute_command("add", ["Walk the dog"])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n2. Listing tasks:")
    result = cli.execute_command("list", [])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n3. Marking a task as complete:")
    result = cli.execute_command("complete", ["1"])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n4. Listing tasks again to see the status change:")
    result = cli.execute_command("list", [])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n5. Updating a task:")
    result = cli.execute_command("update", ["2", "Walk the cat", "And the dog"])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n6. Final list:")
    result = cli.execute_command("list", [])
    result = result.replace("✅", "[DONE]").replace("⬜", "[TODO]")
    print(f"   {result}")

    print("\n7. Testing error handling:")
    result = cli.execute_command("delete", ["999"])
    print(f"   {result}")

    print("\n8. Showing help:")
    result = cli.execute_command("help", [])
    print(f"   {result}")

if __name__ == "__main__":
    demo()