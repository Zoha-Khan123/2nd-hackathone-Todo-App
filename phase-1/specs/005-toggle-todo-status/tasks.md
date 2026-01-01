# Implementation Tasks: Mark Complete / Incomplete Feature

## Phase 1: Setup
- [X] T001 Create feature branch `005-toggle-todo-status` from main
- [X] T002 Verify development environment and dependencies
- [X] T003 Set up testing framework for toggle functionality

## Phase 2: Foundational
- [X] T004 Create console UI method for toggling todo status in `src/ui/console_ui.py`
- [X] T005 Add input validation for Todo ID in console UI
- [X] T006 Implement error handling for invalid Todo ID input
- [X] T007 Add status selection/toggle functionality to UI
- [X] T008 Update main menu to include toggle option

## Phase 3: User Story 1 - Toggle Todo Status (Priority: P1)
- [X] T009 [US1] Implement ID validation phase - prompt user for Todo ID to update status
- [X] T010 [US1] Validate that input is numeric and exists in memory
- [X] T011 [US1] Display error message and re-prompt for invalid ID
- [X] T012 [US1] Implement status selection functionality with explicit choice
- [X] T013 [US1] Validate status selection is either "Complete" or "Incomplete"
- [X] T014 [US1] Handle invalid status responses with re-prompt
- [X] T015 [US1] Call TodoService.update_todo method with new status
- [X] T016 [US1] Display success message with updated Todo ID and new status
- [X] T017 [US1] Return to main menu after operation completes
- [X] T018 [US1] Validate updated_at timestamp is properly updated

## Phase 4: User Story 2 - Handle Invalid Todo ID (Priority: P2)
- [X] T019 [US2] Handle scenario when no Todos exist in memory
- [X] T020 [US2] Handle invalid Todo ID (non-existent ID) with appropriate error message
- [X] T021 [US2] Handle user cancellation of operation
- [X] T022 [US2] Ensure application remains stable under all error conditions

## Phase 5: User Story 3 - Automatic Toggle (Priority: P3)
- [X] T023 [US3] Implement automatic toggle functionality that flips current status
- [X] T024 [US3] Determine current status of selected Todo before toggling
- [X] T025 [US3] Toggle status from Complete to Incomplete or vice versa
- [X] T026 [US3] Update updated_at timestamp when status is toggled
- [X] T027 [US3] Display success message with updated Todo ID and new status

## Phase 6: Polish
- [X] T028 Add success and error messages with clear feedback
- [X] T029 Ensure consistent UI/UX with existing application patterns
- [X] T030 Add logging for toggle operations (optional)
- [X] T031 Write unit tests for toggle functionality
- [X] T032 Write integration tests for UI and service layer interaction
- [X] T033 Update main menu option number to 5 for toggle functionality

## Phase 7: Validation
- [X] T034 Test successful toggling of existing Todo's status
- [X] T035 Test error handling for invalid Todo ID
- [X] T036 Test user cancellation of toggle operation
- [X] T037 Test automatic toggle functionality
- [X] T038 Verify updated_at timestamp is properly updated
- [X] T039 Confirm in-memory only constraint is maintained
- [X] T040 Run existing test suite to ensure no regressions

## Dependencies & Integration Points
- TodoService.update_todo method (already exists)
- TodoService.get_todo method (already exists)
- Console UI components
- Main application loop

## Parallel Execution Examples
- Tasks T004-T008 can be developed in parallel with service layer tasks
- User stories 1, 2, and 3 can be developed sequentially as they build on each other
- Testing tasks (T031-T032) can be done in parallel after core functionality is implemented

## Implementation Strategy
- MVP First: Implement User Story 1 (core toggle functionality) to deliver immediate value
- Incremental Delivery: Add error handling (US2) and automatic toggle (US3) in subsequent phases