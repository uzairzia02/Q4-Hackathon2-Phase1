# Quickstart Guide: Phase 1 Todo App

## Prerequisites
- Python 3.11 or higher
- UV package manager (for environment setup)

## Setup

1. **Create virtual environment**:
   ```bash
   uv venv
   ```

2. **Activate virtual environment**:
   ```bash
   # On Windows
   .venv\Scripts\activate

   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies** (if any):
   ```bash
   # For Phase 1, no external dependencies are required
   # All functionality uses Python standard library
   ```

## Running the Application

1. **Start the application**:
   ```bash
   python -m src.todo_app
   ```

2. **The application will display the interactive prompt**:
   ```
   todo>
   ```

## Available Commands

### Add a Task
```
todo> add "Task Title" "Optional Description"
```
- Creates a new task with an auto-incremented ID
- Title is required, description is optional
- Example: `add "Buy groceries" "Milk, bread, eggs"`

### List All Tasks
```
todo> list
```
or
```
todo> view
```
- Displays all tasks with their ID, title, description, and status
- Shows [✅] for completed tasks and [⬜] for incomplete tasks

### Update a Task
```
todo> update <id> "New Title" "Optional New Description"
```
- Updates the title and description of the task with the specified ID
- Example: `update 1 "Updated title" "Updated description"`

### Delete a Task
```
todo> delete <id>
```
- Removes the task with the specified ID
- Example: `delete 1`

### Mark Task as Complete
```
todo> complete <id>
```
- Marks the task with the specified ID as completed
- Example: `complete 1`

### Mark Task as Incomplete
```
todo> incomplete <id>
```
- Marks the task with the specified ID as incomplete
- Example: `incomplete 1`

### Help
```
todo> help
```
- Displays help information with all available commands

### Quit
```
todo> quit
```
or
```
todo> exit
```
- Exits the application gracefully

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
Task 1 updated: [✅] Buy groceries - Milk, bread, eggs

todo> list
1. [✅] Buy groceries - Milk, bread, eggs
2. [⬜] Walk the dog

todo> quit
Goodbye!
```

## Error Handling

- Invalid commands will display an error message
- Non-existent task IDs will display an appropriate error
- Missing required arguments will show the correct syntax
- Empty titles will result in an error message

## Development

### Running Tests
```bash
# Run all tests
python -m pytest

# Run unit tests
python -m pytest tests/unit/

# Run integration tests
python -m pytest tests/integration/
```

### Code Style
- Follow PEP8 guidelines
- Include docstrings for all functions and classes
- Use meaningful variable and function names