# Implementation Plan: Mark Complete / Incomplete Feature

## Technical Context

This feature allows users to toggle the completion status of existing Todo items from memory through a terminal interface. The implementation follows the specification requirements while adhering to the project constitution's constraints on in-memory storage and clean architecture.

**Unknowns resolved** (from research.md):
- Toggle functionality: TodoService.update_todo method already exists and can handle status updates
- UI input collection: Dedicated prompt methods for ID and status selection
- Error handling: Try-catch blocks with clear error messages
- Success feedback: Clear success message with updated Todo ID and status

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
- Todo entity with completed status field for toggling
- In-memory storage using dictionary structure
- Update of selected Todo's completion status only
- Update of updated_at timestamp when status changes

### 1.2 Component Architecture
- **UI Layer**: `src/ui/console_ui.py` - Handles user input/output for status toggling
- **Service Layer**: `src/services/todo_service.py` - Business logic for status updates
- **Model Layer**: `src/models/todo.py` - Data structure (unchanged)

### 1.3 Implementation Tasks
1. Create console UI method for toggling todo status
2. Handle ID validation and error cases
3. Implement status selection/toggle functionality
4. Validate inputs according to specification
5. Update the todo using service layer
6. Provide clear feedback to the user

## Phase 2: Implementation Strategy

### 2.1 ID Validation
- Prompt user for Todo ID to update status
- Validate input is numeric
- Check if Todo exists in memory using get_todo method
- Handle invalid ID with error message and re-prompt

### 2.2 Status Selection
- Determine current status of the selected Todo
- Offer option to toggle automatically or select new status explicitly
- Validate status selection is either "Complete" or "Incomplete"
- Handle invalid status responses with re-prompt

### 2.3 Status Update Processing
- Use TodoService.update_todo method to change the completion status
- Ensure only selected Todo's status is changed
- Update the updated_at timestamp appropriately
- No other Todos are affected

### 2.4 User Feedback
- Display success message with updated Todo ID and new status
- Handle cancellation scenario appropriately
- Return to main menu after operation

### 2.5 Error Handling
- Handle non-existent Todo ID
- Handle invalid status selection responses
- Handle cancellation
- Ensure application remains stable

## Dependencies & Integration Points

- TodoService.update_todo method (already exists)
- TodoService.get_todo method (already exists)
- Console UI components
- Main application loop

## Risk Assessment

- **Low Risk**: Update functionality already exists in service layer
- **Low Risk**: Integration with existing components straightforward
- **Medium Risk**: Status validation and proper timestamp updates (addressed with proper validation)

## Success Criteria for Implementation

- [ ] User can successfully toggle an existing todo's status by ID
- [ ] User receives appropriate error feedback for invalid Todo ID
- [ ] User can choose between automatic toggle or explicit status selection
- [ ] Only the selected Todo's status is updated (no other todos affected)
- [ ] Success message is displayed upon successful status update
- [ ] updated_at timestamp is properly updated
- [ ] No data persisted to disk (in-memory only)