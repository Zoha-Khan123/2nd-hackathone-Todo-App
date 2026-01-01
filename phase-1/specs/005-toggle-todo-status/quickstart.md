# Quickstart Guide: Mark Complete / Incomplete Feature

## Overview
This guide provides a quick overview of how to implement and use the Mark Complete / Incomplete feature in the Todo application.

## Integration Points

### UI Layer
- Add `toggle_todo_status()` method to `ConsoleUI` class in `src/ui/console_ui.py`
- Update main menu to include option for "Mark Complete / Incomplete"
- Connect menu option to UI method

### Service Layer
- Use existing `TodoService.update_todo()` method to update completion status
- Use `TodoService.get_todo()` method to validate Todo exists before update

## Implementation Steps

### 1. UI Implementation
```python
def toggle_todo_status(self) -> bool:
    """
    Handle the process of toggling a todo's completion status.

    Returns:
        True if status was updated successfully, False otherwise
    """
    # Implementation details...
```

### 2. Main Menu Integration
- Add option "Mark Complete / Incomplete" to main menu (typically option 5)
- Call `console_ui.toggle_todo_status()` when selected

### 3. Input Validation
- Validate Todo ID is numeric and exists in memory
- Provide clear error messages for invalid inputs
- Allow user to cancel operation

## Key Methods

### For Automatic Toggle
- Get current status of selected Todo
- Switch status from Complete ↔ Incomplete
- Update in memory and refresh timestamp

### For Explicit Selection
- Allow user to choose "Complete" or "Incomplete"
- Validate selection is valid
- Update in memory and refresh timestamp

## Testing Considerations

### Success Cases
- Valid Todo ID with status toggle
- Valid Todo ID with explicit status selection
- Proper timestamp updates

### Error Cases
- Invalid Todo ID
- Non-existent Todo ID
- Invalid status selection

## Success Indicators
- Clear success message: "Todo <ID> marked as [Complete/Incomplete]"
- Updated timestamp on Todo
- Proper return to main menu