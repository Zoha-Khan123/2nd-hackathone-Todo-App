# Data Model: Update Todo Feature

## Todo Entity (Updated Properties)

### Attributes
- **id**: `int` (unchanged during update)
  - Unique identifier that remains constant during updates
  - Retrieved from existing Todo object
  - Cannot be modified during update operation

- **title**: `str` (can be updated)
  - Required string (non-empty after whitespace removal)
  - Must contain at least one non-whitespace character if provided
  - Maximum length: 255 characters (practical limit)

- **description**: `str` (can be updated)
  - Optional string (may be empty)
  - Maximum length: 1000 characters (practical limit)

- **completed**: `bool` (unchanged during update)
  - Boolean indicating completion status
  - Remains unchanged during update operations
  - Default: False for newly created todos

- **created_at**: `datetime` (unchanged during update)
  - Timestamp when the todo was originally created
  - ISO format string representation
  - Remains unchanged during update operations

- **updated_at**: `datetime` (updated during update)
  - Timestamp when the todo was last modified
  - Automatically updated when changes are made
  - Initially same as created_at for new todos

### Validation Rules
- Title must not be empty after stripping whitespace (if provided for update)
- Title must be a string
- Description must be a string (empty allowed)
- Completed must remain unchanged during update
- Timestamps must be valid datetime objects

### State Transitions
- No state transitions during update (completed status unchanged)
- Updated_at timestamp updated when changes are made

## Service Layer Interface

### TodoService.update_todo(todo_id: int, title: str = None, description: str = None) -> Todo or None
**Purpose**: Updates an existing Todo with the provided parameters
**Parameters**:
- `todo_id`: ID of the Todo to update (required)
- `title`: New title (optional, None to skip)
- `description`: New description (optional, None to skip)
**Returns**: Updated Todo instance or None if ID not found
**Side Effects**: Updates todo in in-memory storage, updates updated_at timestamp
**Error Conditions**: Returns None if todo_id doesn't exist

### TodoService.validate_title(title: str) -> bool
**Purpose**: Validates that title meets requirements
**Parameters**:
- `title`: String to validate
**Returns**: True if valid, False otherwise
**Side Effects**: None

## In-Memory Storage Structure

### TodoRepository
- Stores todos in a dictionary: `{id: Todo}`
- Maintains ID uniqueness (unchanged during updates)
- Thread-safe operations (if needed)
- No persistence beyond application runtime