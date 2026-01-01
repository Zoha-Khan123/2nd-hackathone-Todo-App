# Todo Service Contract: Add Todo Feature

## Overview
This contract defines the interface and behavior for the Add Todo functionality.

## Function: add_todo

### Signature
```
add_todo(title: str, description: str = "") -> Todo
```

### Purpose
Creates a new Todo item in memory with the provided title and optional description.

### Parameters
- `title` (string, required): The title of the new todo
  - Must not be empty or whitespace-only
  - Must be a valid string
- `description` (string, optional): The description of the new todo
  - May be empty
  - Default value: empty string

### Returns
- `Todo` object with the following properties:
  - `id`: Unique integer identifier
  - `title`: The provided title
  - `description`: The provided description
  - `completed`: Boolean, default False
  - `created_at`: ISO format timestamp
  - `updated_at`: ISO format timestamp (same as created_at for new items)

### Behavior
1. Validates that the title is not empty after whitespace removal
2. Generates a unique ID for the new todo
3. Sets the completed status to False
4. Sets the created_at and updated_at timestamps
5. Stores the new todo in memory
6. Returns the created Todo object

### Error Conditions
- If title is empty or whitespace-only:
  - Throws ValueError with message "Title cannot be empty"
  - Does not create a todo
  - Does not modify existing todos

### Side Effects
- Adds a new todo to the in-memory storage
- Increments the internal ID counter

### Performance Requirements
- Must complete within 1 second
- Should not block the main thread significantly

### Constraints
- All data remains in memory only
- No data persistence beyond application lifetime
- ID uniqueness is guaranteed only within current runtime