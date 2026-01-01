# Todo Service Contract: Mark Complete / Incomplete Feature

## Overview
This contract defines the interface and behavior for the Mark Complete / Incomplete functionality.

## Function: update_todo (for status updates)

### Signature
```
update_todo(todo_id: int, title: Optional[str] = None, description: Optional[str] = None, completed: Optional[bool] = None) -> Todo or None
```

### Purpose
Updates the completion status of an existing Todo item in memory.

### Parameters
- `todo_id` (int, required): The ID of the Todo to update
  - Must exist in memory
  - Must be a valid integer
- `completed` (bool, optional): The new completion status
  - If provided, updates the completion status
  - If None, completion status remains unchanged

### Returns
- `Todo`: The updated Todo object if update was successful
- `None`: If Todo was not found

### Behavior
1. Validates that the todo_id exists in memory
2. Updates the completed field if provided
3. Updates the updated_at timestamp to current time
4. Returns the updated Todo object if successful
5. Returns None if Todo was not found

### Error Conditions
- If todo_id does not exist in memory, returns None
- No exceptions are raised, safe to call with invalid IDs

### Side Effects
- Updates the completed status of the specified Todo
- Updates the updated_at timestamp of the specified Todo
- No other Todos are affected
- Memory usage remains the same (only field values change)

### Performance Requirements
- Must complete within 1 second
- Should not block the main thread significantly

### Constraints
- All data remains in memory only
- No data persistence beyond application lifetime
- Only the specified Todo is modified
- updated_at timestamp must be updated when status changes

## Function: get_todo (for validation)

### Signature
```
get_todo(todo_id: int) -> Todo or None
```

### Purpose
Retrieves a Todo by ID for status confirmation before update.

### Parameters
- `todo_id` (int, required): The ID of the Todo to retrieve

### Returns
- `Todo`: The Todo object if found
- `None`: If no Todo with the given ID exists

### Behavior
1. Looks up the Todo in memory by ID
2. Returns the Todo object if found
3. Returns None if not found

### Constraints
- Read-only operation, does not modify data
- Safe to call with invalid IDs