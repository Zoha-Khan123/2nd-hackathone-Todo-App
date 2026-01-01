# Data Model: Delete Todo Feature

## Todo Entity (For Deletion)

### Attributes
- **id**: `int` (used for deletion)
  - Unique identifier for the Todo to be deleted
  - Retrieved from existing Todo object
  - Cannot be modified during deletion

- **title**: `str` (removed during deletion)
  - Required string (non-empty, non-whitespace)
  - Used for display before deletion confirmation

- **description**: `str` (removed during deletion)
  - Optional string (may be empty)
  - Used for display before deletion confirmation

- **completed**: `bool` (removed during deletion)
  - Boolean indicating completion status
  - Used for display before deletion confirmation

- **created_at**: `datetime` (removed during deletion)
  - Timestamp when the todo was created
  - ISO format string representation
  - Removed when Todo is deleted

- **updated_at**: `datetime` (removed during deletion)
  - Timestamp when the todo was last modified
  - ISO format string representation
  - Removed when Todo is deleted

### Validation Rules
- Todo ID must exist in memory to be deleted
- Only the selected Todo should be affected by deletion
- No other Todos should be modified during deletion

### State Transitions
- From: Todo exists in memory
- To: Todo removed from memory
- Action: delete_todo(todo_id) operation

## Service Layer Interface

### TodoService.delete_todo(todo_id: int) -> bool
**Purpose**: Removes an existing Todo from memory
**Parameters**:
- `todo_id`: ID of the Todo to delete (required)
**Returns**: True if deletion was successful, False if Todo not found
**Side Effects**: Removes todo from in-memory storage
**Error Conditions**: Returns False if todo_id doesn't exist

### TodoService.get_todo(todo_id: int) -> Todo or None
**Purpose**: Retrieves a Todo by ID for confirmation display
**Parameters**:
- `todo_id`: ID of the Todo to retrieve
**Returns**: Todo instance if found, None if not found
**Side Effects**: None

## In-Memory Storage Structure

### TodoRepository
- Stores todos in a dictionary: `{id: Todo}`
- Maintains ID uniqueness
- Thread-safe operations (if needed)
- No persistence beyond application runtime
- Upon deletion, entry is removed from dictionary