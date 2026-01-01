# Todo Service Contract: Update Todo Feature

## Overview
This contract defines the interface and behavior for the Update Todo functionality.

## Function: update_todo

### Signature
```
update_todo(todo_id: int, title: str = None, description: str = None) -> Todo or None
```

### Purpose
Updates an existing Todo item in memory with the provided parameters.

### Parameters
- `todo_id` (int, required): The ID of the Todo to update
  - Must exist in memory
  - Must be a valid integer
- `title` (string, optional): The new title for the Todo
  - If provided, must not be empty or whitespace-only
  - If None, the existing title is kept unchanged
- `description` (string, optional): The new description for the Todo
  - If provided, may be empty
  - If None, the existing description is kept unchanged

### Returns
- `Todo` object with updated values if the Todo was found and updated
- `None` if no Todo with the given ID exists

### Behavior
1. Validates that the todo_id exists in memory
2. If title is provided, validates that it is not empty
3. Updates the specified fields of the Todo
4. Sets the updated_at timestamp to current time
5. Returns the updated Todo object

### Error Conditions
- If todo_id does not exist:
  - Returns None
  - Does not modify any data
- If title is provided but is empty:
  - Returns None
  - Does not modify any data

### Side Effects
- Updates the specified Todo in memory
- Updates the updated_at timestamp of the Todo
- No other Todos are affected

### Performance Requirements
- Must complete within 1 second
- Should not block the main thread significantly

### Constraints
- All data remains in memory only
- No data persistence beyond application lifetime
- Only the specified Todo is modified
- Todo ID remains unchanged