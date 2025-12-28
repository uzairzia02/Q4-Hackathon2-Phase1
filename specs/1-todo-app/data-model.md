# Data Model: Phase 1 Todo App

## Task Entity

### Structure
The Task entity is represented as a dictionary with the following fields:

```python
{
    "id": int,           # Auto-incremented unique identifier starting from 1
    "title": str,        # Required task title
    "description": str,  # Optional task description (can be empty string)
    "completed": bool    # Boolean indicating completion status (default: False)
}
```

### Field Specifications

| Field | Type | Required | Default | Constraints | Validation |
|-------|------|----------|---------|-------------|------------|
| id | int | Yes | Auto-generated | Must be unique, positive integer | Auto-incremented from 1 |
| title | str | Yes | N/A | Must not be empty or None | Check for non-empty string |
| description | str | No | "" | N/A | Accepts empty string or any string |
| completed | bool | Yes | False | Must be boolean value | Type check for boolean |

### Example Instance
```python
task = {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "completed": False
}
```

## Task Operations

### Creation
- `id` is automatically assigned as the next available integer
- `title` is set from user input (validated to be non-empty)
- `description` is set from user input or defaults to empty string
- `completed` is set to `False` by default

### Update
- `id` remains unchanged
- `title` can be modified (validated to be non-empty)
- `description` can be modified
- `completed` can be toggled between `True` and `False`

### State Transitions
- `completed` field can transition between `True` (completed) and `False` (incomplete) based on user commands
- `id` remains constant throughout the task lifecycle
- `title` and `description` can be modified during update operations

## Data Validation Rules

1. **Title Required**: Every task must have a non-empty title
2. **ID Uniqueness**: Each task must have a unique ID
3. **Type Consistency**: Fields must maintain their expected data types
4. **ID Sequence**: New tasks receive the next available ID number
5. **Boolean Status**: The completed field must be a boolean value

## Data Relationships

- The Task entity exists independently with no relationships to other entities
- All tasks are stored in a single in-memory list
- Task IDs serve as unique identifiers for retrieval and modification operations