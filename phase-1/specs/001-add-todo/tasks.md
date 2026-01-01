# Implementation Tasks: Add Todo Feature

## Feature Overview
This document outlines the implementation tasks for the Add Todo feature. The feature allows users to create new Todo items in memory through a terminal interface, following the specification requirements while adhering to the project constitution's constraints.

## Phase 1: Setup
Initialize project structure and foundational components required for all user stories.

- [X] T001 Create project directory structure: src/models/, src/services/, src/ui/
- [X] T002 Set up main application entry point in main.py
- [X] T003 Verify Python 3.13+ compatibility and update pyproject.toml if needed

## Phase 2: Foundational Components
Implement blocking prerequisites that all user stories depend on.

- [X] T004 [P] Create Todo data model in src/models/todo.py with id, title, description, completed, created_at, updated_at attributes
- [X] T005 [P] Implement Todo validation logic (title must not be empty after whitespace removal)
- [X] T006 [P] Create TodoService class in src/services/todo_service.py
- [X] T007 [P] Implement ID generation mechanism (auto-incrementing counter)
- [X] T008 [P] Implement in-memory storage using dictionary in TodoService
- [X] T009 [P] Create timestamp utility functions for created_at and updated_at

## Phase 3: User Story 1 - Add Todo with Title and Description
Primary user story: User can successfully add a Todo with title and description.

- [X] T010 [US1] Implement TodoService.add_todo(title: str, description: str = "") method
- [X] T011 [US1] Set default values for new Todo (completed=False, timestamps)
- [X] T012 [US1] Implement ID assignment for new Todo items
- [X] T013 [US1] Store new Todo in in-memory collection
- [X] T014 [P] [US1] Create console UI function to prompt for title in src/ui/console_ui.py
- [X] T015 [P] [US1] Create console UI function to prompt for description in src/ui/console_ui.py
- [X] T016 [US1] Integrate UI input collection with TodoService.add_todo
- [X] T017 [US1] Display success message with assigned Todo ID
- [X] T018 [US1] Return user to main menu after successful creation
- [X] T019 [US1] Create independent test criteria: User can add todo with title and description

## Phase 4: User Story 2 - Error Handling for Invalid Input
User receives appropriate error feedback for invalid input.

- [X] T020 [US2] Implement title validation in TodoService.validate_title(title: str) method
- [X] T021 [US2] Check that title is not empty or whitespace-only
- [X] T022 [US2] Raise ValueError with appropriate message when title is invalid
- [X] T023 [US2] Handle validation errors in UI layer
- [X] T024 [US2] Display clear error message when title is invalid
- [X] T025 [US2] Prompt user to re-enter title when invalid
- [X] T026 [US2] Ensure application does not crash on invalid input
- [X] T027 [US2] Create independent test criteria: Error handling works gracefully

## Phase 5: User Story 3 - Unique Identifier Assignment
New Todos are properly stored in memory with unique identifiers.

- [X] T028 [US3] Verify ID uniqueness mechanism in TodoService
- [X] T029 [US3] Test ID assignment with multiple consecutive Todo creations
- [X] T030 [US3] Ensure no existing Todos are modified when adding new ones
- [X] T031 [US3] Create independent test criteria: Unique IDs assigned automatically

## Phase 6: User Story 4 - Default Status and Timestamps
New Todos are marked as incomplete by default with proper timestamps.

- [X] T032 [US4] Verify completed status defaults to False for new Todos
- [X] T033 [US4] Verify created_at timestamp is set when Todo is created
- [X] T034 [US4] Verify updated_at timestamp is set when Todo is created
- [X] T035 [US4] Create independent test criteria: Default values set correctly

## Phase 7: Polish & Cross-Cutting Concerns
Final integration, testing, and refinement.

- [X] T036 Integrate all components with main application flow
- [X] T037 Test complete user flow: menu selection → input → validation → storage → feedback
- [X] T038 Verify in-memory constraint: no data persisted to disk
- [X] T039 Performance test: ensure Todo creation completes within 1 second
- [X] T040 Error handling test: verify all error scenarios handled gracefully
- [X] T041 Code review: ensure functions are under 20 lines per constitution
- [X] T042 Code review: verify clear separation between UI, service, and model layers
- [X] T043 Final acceptance test: validate all acceptance criteria from spec

## Dependencies & Execution Order

### Story Dependencies
- All stories depend on Phase 2 (Foundational Components)
- No inter-story dependencies (each can be implemented independently)

### Parallel Execution Opportunities
- Tasks T004-T009 can be executed in parallel during Phase 2
- UI tasks T014-T015 can be executed in parallel during Phase 3
- Tasks T020-T026 can be executed in parallel during Phase 4

### Critical Path
- Phase 1 → Phase 2 → Phase 3 (core functionality) → Phase 7 (final polish)

## Implementation Strategy

### MVP Scope (Phase 3 only)
- Implement the core functionality to add a Todo with title and description
- Basic validation and storage
- Simple success feedback

### Incremental Delivery
- Phase 3: Core add functionality (MVP)
- Phase 4: Error handling
- Phase 5: ID uniqueness verification
- Phase 6: Default values verification
- Phase 7: Final integration and polish

## Independent Test Criteria by Story

### US1: Add Todo with Title and Description
- User can enter title and description
- Todo is created in memory with assigned ID
- Success message displays with the assigned ID
- User returns to main menu

### US2: Error Handling for Invalid Input
- Invalid title (empty/whitespace) is rejected
- Clear error message is displayed
- User is prompted to re-enter title
- Application does not crash

### US3: Unique Identifier Assignment
- Each new Todo receives a unique ID
- No ID collisions occur
- Existing Todos are not modified

### US4: Default Status and Timestamps
- New Todos have completed=False by default
- Both created_at and updated_at timestamps are set
- Timestamps are in proper format