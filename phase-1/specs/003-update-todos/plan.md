# Implementation Plan: Update Todo Feature

## Technical Context

This feature allows users to update the details of an existing Todo item in memory through a terminal interface. The implementation follows the specification requirements while adhering to the project constitution's constraints on in-memory storage and clean architecture.

**Unknowns resolved** (from research.md):
- Update functionality: TodoService.update_todo method already exists with partial update capability
- UI input collection: Use separate prompts for each field with optional input handling
- ID validation: Use existing get_todo method to validate ID exists
- Input validation: Leverage existing validation from TodoService
- Error handling: Use try-catch blocks with clear error messages
- No changes handling: Compare input with existing values before updating

## Constitution Check

This plan aligns with the project constitution:

✅ **In-Memory First Principle**: All data stored in memory only, no persistence
✅ **Clean Code Standards**: Separation of UI, business logic, and data models
✅ **Error Handling**: Graceful handling of invalid input without crashes
✅ **UI/UX Requirements**: Clear, numbered terminal interface with feedback
✅ **Implementation Rules**: Functions under 20 lines, clear separation of concerns
✅ **Technical Architecture**: Python 3.13+, standard library only

## Gates Evaluation

**GATE 1: Constitution Compliance** - PASSED
All implementation approaches comply with constitutional requirements.

**GATE 2: Specification Alignment** - PASSED
Implementation plan addresses all functional requirements from the spec.

**GATE 3: Architecture Consistency** - PASSED
Plan maintains clear separation between UI, service, and model layers.

## Phase 0: Research Summary
Completed - see `research/research.md` for detailed findings on technology choices and implementation approaches.

## Phase 1: Design & Architecture

### 1.1 Data Model
- Todo entity with updatable title and description
- Unchanged ID and timestamps (created_at, completed status)
- Updated updated_at timestamp when changes are made

### 1.2 Component Architecture
- **UI Layer**: `src/ui/console_ui.py` - Handles user input/output for updates
- **Service Layer**: `src/services/todo_service.py` - Business logic for updates
- **Model Layer**: `src/models/todo.py` - Data structure (unchanged)

### 1.3 Implementation Tasks
1. Create console UI method for updating todos
2. Handle ID validation and error cases
3. Collect updated title and description (optional)
4. Validate inputs according to specification
5. Update the todo using service layer
6. Provide clear feedback to the user

## Phase 2: Implementation Strategy

### 2.1 ID Validation
- Prompt user for Todo ID to update
- Validate input is numeric
- Check if Todo exists in memory using get_todo method
- Handle invalid ID with error message and re-prompt

### 2.2 Input Collection
- Prompt for new title (optional - user can skip)
- If entered, validate it's not empty
- Prompt for new description (optional - user can skip)
- Allow empty description if provided

### 2.3 Update Processing
- Use TodoService.update_todo method with partial update capability
- Update updated_at timestamp automatically
- Ensure only selected Todo is modified

### 2.4 User Feedback
- Display success message with updated Todo ID
- Handle "no changes made" scenario appropriately
- Return to main menu after operation

### 2.5 Error Handling
- Handle non-existent Todo ID
- Handle empty title input
- Handle same values input
- Ensure application remains stable

## Dependencies & Integration Points

- TodoService.update_todo method (already exists)
- Console UI components
- Main application loop

## Risk Assessment

- **Low Risk**: Update functionality already exists in service layer
- **Low Risk**: Integration with existing components straightforward
- **Low Risk**: Error handling patterns established from previous features

## Success Criteria for Implementation

- [ ] User can update existing todo's title
- [ ] User can update existing todo's description
- [ ] User receives appropriate error feedback for invalid Todo ID
- [ ] User receives appropriate error feedback for empty title
- [ ] Only the selected Todo is updated (no other todos affected)
- [ ] Updated_at timestamp is updated when changes are made
- [ ] No data persisted to disk (in-memory only)