# Research: Mark Complete / Incomplete Feature Implementation

## Overview
This document captures research findings for implementing the Mark Complete / Incomplete feature, addressing unknowns and dependencies identified during planning.

## Decision: Existing Update Functionality
**Rationale**: The TodoService class already has an `update_todo` method that can handle the required functionality for updating completion status.
**Details**:
- Method signature: `update_todo(todo_id: int, title: Optional[str] = None, description: Optional[str] = None, completed: Optional[bool] = None) -> Todo or None`
- Can update the completed field specifically
- Updates the updated_at timestamp automatically
- Returns the updated Todo if successful, None if Todo not found

## Decision: Status Toggle Strategy
**Rationale**: Implement both automatic toggle and explicit status selection options to provide user flexibility.
**Alternatives considered**:
- Automatic toggle only (simpler but less explicit)
- Explicit selection only (more verbose but clearer)
- Both options (provides maximum flexibility)

## Decision: UI Input Collection Strategy
**Rationale**: Use dedicated prompt methods for getting Todo ID and status selection from user.
**Details**:
- Prompt for Todo ID with validation
- Ask user if they want to toggle automatically or select status explicitly
- Handle invalid inputs gracefully with re-prompting

## Decision: Error Handling Approach
**Rationale**: Use try-catch blocks with clear error messages and continue prompting until valid input is provided.
**Details**:
- Handle invalid Todo IDs with appropriate error messages
- Handle invalid status selection responses
- Ensure application stability under all input conditions

## Decision: Success Feedback
**Rationale**: Display clear success message with the ID of the updated Todo and its new status.
**Details**:
- Confirm which Todo was updated
- Show the new status (Complete/Incomplete)
- Provide immediate feedback
- Return to main menu after successful update

## Technology Stack Confirmed
- Python 3.13+ (as required by constitution)
- Standard library only (as required by constitution)
- No external dependencies beyond what's in pyproject.toml