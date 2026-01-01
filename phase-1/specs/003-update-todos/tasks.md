# Implementation Tasks: Update Todo Feature

## Feature Overview
This document outlines the implementation tasks for the Update Todo feature. The feature allows users to update the details of an existing Todo item in memory through a terminal interface, following the specification requirements while adhering to the project constitution's constraints.

## Phase 1: Setup
Initialize project structure and foundational components required for all user stories.

- [X] T001 Verify existing TodoService.update_todo method exists and functions correctly
- [X] T002 Confirm main application menu has option for "Update Todo" (will be option 3)

## Phase 2: Foundational Components
Implement blocking prerequisites that all user stories depend on.

- [X] T003 [P] Enhance ConsoleUI class with update_todo method in src/ui/console_ui.py
- [X] T004 [P] Create method to prompt for Todo ID in ConsoleUI
- [X] T005 [P] Create method to validate Todo ID exists in memory
- [X] T006 [P] Create method to prompt for updated title in ConsoleUI
- [X] T007 [P] Create method to prompt for updated description in ConsoleUI

## Phase 3: User Story 1 - Update Todo with Title and Description
Primary user story: User can successfully update an existing todo's title and description.

- [X] T008 [US1] Implement retrieval of Todo by ID from TodoService
- [X] T009 [US1] Prompt user for Todo ID to update
- [X] T010 [US1] Prompt user for new title (optional)
- [X] T011 [US1] Prompt user for new description (optional)
- [X] T012 [US1] Validate updated title if provided (not empty)
- [X] T013 [US1] Update the Todo using TodoService.update_todo
- [X] T014 [US1] Display success message with updated Todo ID
- [X] T015 [US1] Update updated_at timestamp automatically
- [X] T016 [US1] Return user to main menu after successful update
- [X] T017 [US1] Create independent test criteria: User can update existing todo's title and description

## Phase 4: User Story 2 - Handle Invalid Todo ID
User receives appropriate error feedback for invalid Todo ID.

- [X] T018 [US2] Validate that provided Todo ID exists in memory
- [X] T019 [US2] Display error message when Todo ID does not exist
- [X] T020 [US2] Prompt user to re-enter valid Todo ID
- [X] T021 [US2] Allow user to cancel operation if needed
- [X] T022 [US2] Ensure application does not crash when invalid ID entered
- [X] T023 [US2] Create independent test criteria: Invalid Todo ID handled appropriately

## Phase 5: User Story 3 - Handle Empty Title Validation
User receives appropriate error feedback for empty title.

- [X] T024 [US3] Validate updated title is not empty when provided
- [X] T025 [US3] Display error message when title is empty
- [X] T026 [US3] Prompt user to re-enter valid title
- [X] T027 [US3] Allow user to skip title update if desired
- [X] T028 [US3] Create independent test criteria: Empty title validation works correctly

## Phase 6: User Story 4 - Handle No Changes Scenario
System handles scenario when user submits same values as before.

- [X] T029 [US4] Check if new values match existing values
- [X] T030 [US4] Display "No changes made" message when values are identical
- [X] T031 [US4] Return to main menu without making updates
- [X] T032 [US4] Create independent test criteria: No changes scenario handled properly

## Phase 7: Polish & Cross-Cutting Concerns
Final integration, testing, and refinement.

- [X] T033 Integrate update todo functionality with main application flow
- [X] T034 Test complete user flow: menu selection → ID input → update → feedback
- [X] T035 Verify in-memory constraint: no data persisted to disk
- [X] T036 Performance test: ensure todo update completes within 1 second
- [X] T037 Error handling test: verify all error scenarios handled gracefully
- [X] T038 Code review: ensure functions are under 20 lines per constitution
- [X] T039 Code review: verify clear separation between UI, service, and model layers
- [X] T040 Final acceptance test: validate all acceptance criteria from spec

## Dependencies & Execution Order

### Story Dependencies
- All stories depend on Phase 2 (Foundational Components)
- No inter-story dependencies (each can be implemented independently)

### Parallel Execution Opportunities
- Tasks T003-T007 can be executed in parallel during Phase 2
- Tasks T018-T022 can be executed in parallel during Phase 4
- Tasks T024-T027 can be executed in parallel during Phase 5

### Critical Path
- Phase 1 → Phase 2 → Phase 3 (core functionality) → Phase 7 (final polish)

## Implementation Strategy

### MVP Scope (Phase 3 only)
- Implement the core functionality to update a Todo's title and description
- Basic validation and updating
- Simple success feedback

### Incremental Delivery
- Phase 3: Core update functionality (MVP)
- Phase 4: Invalid ID handling
- Phase 5: Empty title validation
- Phase 6: No changes handling
- Phase 7: Final integration and polish

## Independent Test Criteria by Story

### US1: Update Todo with Title and Description
- User can enter Todo ID to update
- User can provide new title (optional)
- User can provide new description (optional)
- Todo is updated in memory with new values
- Success message displays with the updated Todo ID
- User returns to main menu

### US2: Handle Invalid Todo ID
- Invalid Todo ID (non-existent) is rejected
- Clear error message is displayed
- User is prompted to re-enter ID
- Application does not crash

### US3: Handle Empty Title Validation
- Empty title input is rejected when provided
- Clear error message is displayed
- User is prompted to re-enter title
- User can skip title update if desired

### US4: Handle No Changes Scenario
- When user submits same values as existing, "No changes made" is displayed
- No updates are performed to the Todo
- User is returned to main menu