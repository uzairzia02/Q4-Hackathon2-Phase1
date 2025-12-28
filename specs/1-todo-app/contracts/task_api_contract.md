# Task API Contract: Phase 1 Todo App

## Overview
This document defines the contract for task operations in the Phase 1 Todo App. This contract ensures consistency between the CLI interface and the underlying task service.

## Task Data Structure
```python
Task = {
    "id": int,
    "title": str,
    "description": str,
    "completed": bool
}
```

## Operations Contract

### 1. Add Task
- **Method**: `add_task(title: str, description: str = "") -> Task`
- **Input**:
  - `title` (required): String with length > 0
  - `description` (optional): String, defaults to empty string
- **Output**: Task object with assigned ID and completed=False
- **Side Effects**: Task added to in-memory storage
- **Error Conditions**:
  - If title is empty or None: raise ValueError
- **Post-condition**: Task count increases by 1, new task has unique ID

### 2. List Tasks
- **Method**: `list_tasks() -> List[Task]`
- **Input**: None
- **Output**: List of all Task objects, sorted by ID
- **Side Effects**: None
- **Error Conditions**: None
- **Post-condition**: Returns all stored tasks

### 3. Get Task
- **Method**: `get_task(task_id: int) -> Task`
- **Input**: `task_id` (required): Integer ID of task to retrieve
- **Output**: Task object with matching ID
- **Side Effects**: None
- **Error Conditions**:
  - If task_id doesn't exist: raise ValueError
- **Post-condition**: Returns specific task or raises error

### 4. Update Task
- **Method**: `update_task(task_id: int, title: str, description: str = "") -> Task`
- **Input**:
  - `task_id` (required): Integer ID of task to update
  - `title` (required): String with length > 0
  - `description` (optional): String, defaults to empty string
- **Output**: Updated Task object
- **Side Effects**: Task modified in in-memory storage
- **Error Conditions**:
  - If task_id doesn't exist: raise ValueError
  - If title is empty or None: raise ValueError
- **Post-condition**: Task properties updated in storage

### 5. Delete Task
- **Method**: `delete_task(task_id: int) -> bool`
- **Input**: `task_id` (required): Integer ID of task to delete
- **Output**: True if deletion successful, False otherwise
- **Side Effects**: Task removed from in-memory storage
- **Error Conditions**:
  - If task_id doesn't exist: raise ValueError
- **Post-condition**: Task count decreases by 1, task no longer exists

### 6. Complete Task
- **Method**: `complete_task(task_id: int, completed: bool) -> Task`
- **Input**:
  - `task_id` (required): Integer ID of task to update
  - `completed` (required): Boolean value for completion status
- **Output**: Updated Task object
- **Side Effects**: Task completion status modified in storage
- **Error Conditions**:
  - If task_id doesn't exist: raise ValueError
- **Post-condition**: Task completion status updated in storage

## CLI Command Contract

### Command Format
```
command [arg1] [arg2] [arg3]...
```

### Command Mappings
| Command | CLI Format | Service Method |
|---------|------------|----------------|
| Add | `add "Title" "Description"` | `add_task(title, description)` |
| List | `list` or `view` | `list_tasks()` |
| Update | `update id "Title" "Description"` | `update_task(id, title, description)` |
| Delete | `delete id` | `delete_task(id)` |
| Complete | `complete id` | `complete_task(id, True)` |
| Incomplete | `incomplete id` | `complete_task(id, False)` |
| Help | `help` | N/A (internal command) |
| Quit | `quit` or `exit` | N/A (internal command) |

## Error Response Format
All error responses follow this format:
```
Error: [descriptive error message]
```

## Validation Rules
1. Task titles must be non-empty strings
2. Task IDs must be positive integers
3. Task IDs must exist in the current task list
4. All operations must preserve data integrity
5. Completed status must be a boolean value