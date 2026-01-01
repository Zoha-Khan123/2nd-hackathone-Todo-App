# Implementation Plan: Add Todo Feature

## Technical Context

This feature allows users to create new Todo items in memory through a terminal interface. The implementation follows the specification requirements while adhering to the project constitution's constraints on in-memory storage and clean architecture.

**Unknowns resolved** (from research.md):
- Data model: Python dataclass with validation
- ID generation: Auto-incrementing integer counter
- Timestamp format: ISO format datetime
- Storage: In-memory dictionary with thread-safe operations
- Error handling: While loops with clear messages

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
- Todo dataclass with validation
- Auto-generated IDs and timestamps
- In-memory storage using dictionary

### 1.2 Component Architecture
- **UI Layer**: `src/ui/console_ui.py` - Handles user input/output
- **Service Layer**: `src/services/todo_service.py` - Business logic
- **Model Layer**: `src/models/todo.py` - Data structure

### 1.3 Implementation Tasks
1. Create Todo data model with validation
2. Implement TodoService with add_todo functionality
3. Create console UI for input collection
4. Integrate components in main application flow

## Phase 2: Implementation Strategy

### 2.1 UI Input Collection
- Display clear prompts for title and description
- Validate input according to specification
- Handle cancellation gracefully

### 2.2 Service Layer Implementation
- Implement validation logic
- Handle ID generation and assignment
- Set default values (completed=False, timestamps)
- Store in memory

### 2.3 Error Handling
- Validate title is not empty/whitespace
- Provide clear error messages
- Allow re-entry without crashing

### 2.4 Success Flow
- Display success message with assigned ID
- Return to main menu
- Maintain application loop

## Dependencies & Integration Points

- Todo model (to be created)
- TodoService (to be created)
- Console UI components
- Main application loop

## Risk Assessment

- **Low Risk**: Input validation and error handling well-defined
- **Low Risk**: In-memory storage straightforward to implement
- **Medium Risk**: Thread safety if concurrent access needed (likely not required)

## Success Criteria for Implementation

- [ ] User can add todo with title and description
- [ ] Validation prevents empty titles
- [ ] Unique IDs assigned automatically
- [ ] Default values set correctly
- [ ] Success feedback provided
- [ ] Error handling works gracefully
- [ ] No data persisted to disk