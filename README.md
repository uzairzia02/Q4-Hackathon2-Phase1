# Todo App

A command-line console application for managing tasks with in-memory storage only.

## Features

- Add, view, update, delete, and mark tasks as complete/incomplete
- Interactive REPL with `todo>` prompt
- Status indicators: [✅] for completed, [⬜] for incomplete
- User-friendly error messages
- No external dependencies (pure Python standard library)

## Commands

- `add "Title" ["Description"]` - Add a new task
- `list` or `view` - List all tasks
- `update <id> "Title" ["Description"]` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show help information
- `quit` or `exit` - Exit the application

## Installation

This application uses Python standard library only, so no additional dependencies are required.

## Usage

Run the application with:

```bash
python -m src.todo_app
```

## Example Session

```
todo> add "Buy groceries" "Milk, bread, eggs"
Task 1 added: [⬜] Buy groceries - Milk, bread, eggs

todo> add "Walk the dog"
Task 2 added: [⬜] Walk the dog

todo> list
1. [⬜] Buy groceries - Milk, bread, eggs
2. [⬜] Walk the dog

todo> complete 1
Task 1 marked as completed: [✅] Buy groceries - Milk, bread, eggs

todo> list
1. [✅] Buy groceries - Milk, bread, eggs
2. [⬜] Walk the dog

todo> quit
Goodbye!
```