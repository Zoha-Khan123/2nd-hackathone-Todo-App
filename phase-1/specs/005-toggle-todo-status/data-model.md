# Data Model: Mark Complete / Incomplete Feature

## Todo Entity (For Status Updates)

### Attributes
- **id**: `int` (used for identification)
  - Unique identifier for the Todo to be updated
  - Retrieved from existing Todo object
  - Cannot be modified during status update

- **title**: `str` (unchanged during status update)
  - Required string (non-empty, non-whitespace)
  - Remains unchanged during status update
  - Used for display purposes

- **description**: `str` (unchanged during status update)
  - Optional string (may be empty)
  - Remains unchanged during status update
  - Used for display purposes

- **completed**: `bool` (updated during status toggle)
  - Boolean indicating completion status
  - Changed from current state to opposite state during toggle
  - Can be set to True (Complete) or False (Incomplete)

- **created_at**: `datetime` (unchanged during status update)
  - Timestamp when the todo was created
  - ISO format string representation
  - Remains unchanged when status is updated

- **updated_at**: `datetime` (updated during status toggle)
  - Timestamp when the todo was last modified
  - ISO format string representation
  - Updated to current time when status is changed

### Validation Rules
- Todo ID must exist in memory to update status
- Only the selected Todo should be affected by status update
- No other Todos should be modified during status update
- Status can only be True (Complete) or False (Incomplete)

### State Transitions
- From: Todo exists with status X
- To: Todo exists with status !X (opposite of X)
- Action: update_todo(todo_id, completed=new_status) operation

## Service Layer Interface

### TodoService.update_todo(todo_id: int, title: Optional[str] = None, description: Optional[str] = None, completed: Optional[bool] = None) -> Todo or None
**Purpose**: Updates an existing Todo's completion status
**Parameters**:
- `todo_id`: ID of the Todo to update (required)
- `completed`: New completion status (optional, if None, status remains unchanged)
**Returns**: Updated Todo instance if successful, None if Todo not found
**Side Effects**: Updates todo in in-memory storage and updates updated_at timestamp
**Error Conditions**: Returns None if todo_id doesn't exist

### TodoService.get_todo(todo_id: int) -> Todo or None
**Purpose**: Retrieves a Todo by ID for status confirmation before update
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
- Upon status update, only the specific Todo's completed field and updated_at timestamp are modified