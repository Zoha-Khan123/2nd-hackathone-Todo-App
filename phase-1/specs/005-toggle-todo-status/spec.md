# Feature Specification: Mark Complete / Incomplete

**Feature Branch**: `005-toggle-todo-status`
**Created**: 2026-01-01
**Status**: Draft
**Input**: User description: "📄 Feature Specification
Mark Complete / Incomplete
1. Feature Name

Mark Complete / Incomplete

2. Feature Purpose

The purpose of this feature is to allow the user to toggle the completion status of an existing Todo item in memory.

This ensures that the user can update the task’s status as done or undone efficiently.

3. Preconditions

The application is running

At least zero or more Todos may exist in memory

The main menu is visible

4. User Trigger

The user selects the “Mark Complete / Incomplete” option from the main menu by entering the corresponding menu number.

5. Required Inputs

Todo ID

Required

Must exist in memory

New Status (Complete/Incomplete)

Optional: system may toggle automatically if desired

6. Successful Behavior
Given

User selects the feature

User provides a valid Todo ID

When

User chooses to mark the Todo as complete or incomplete

Then

The selected Todo’s completed status is updated

updated_at timestamp is updated

A success message is displayed:

Todo <ID> marked as Complete


or

Todo <ID> marked as Incomplete


User is returned to the main menu

7. Validation Rules

Todo ID must exist

Only the selected Todo is modified

Status can only be Complete or Incomplete

8. Error Scenarios
8.1 Invalid Todo ID

Given

User enters a Todo ID that does not exist"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Toggle Todo Status (Priority: P1)

A user wants to update the completion status of an existing todo item to reflect its current state. The user navigates to the main menu, selects the "Mark Complete / Incomplete" option, enters the todo ID, and chooses whether to mark it as complete or incomplete.

**Why this priority**: This is the core functionality of the feature that enables users to manage their task completion status.

**Independent Test**: Can be fully tested by selecting the menu option, providing a valid todo ID, and verifying that the todo's completion status is updated correctly while delivering the value of task status management.

**Acceptance Scenarios**:

1. **Given** a todo exists in memory with an ID, **When** user selects "Mark Complete / Incomplete" and provides the ID with a status choice, **Then** the todo's completion status is updated and a success message is displayed
2. **Given** a todo exists in memory, **When** user selects the feature and toggles the status, **Then** the updated_at timestamp is updated to reflect the change

---

### User Story 2 - Handle Invalid Todo ID (Priority: P2)

A user attempts to mark a todo as complete/incomplete but enters an ID that does not exist in memory. The system should provide appropriate feedback and allow the user to try again.

**Why this priority**: Error handling is important for user experience and system reliability.

**Independent Test**: Can be tested by entering a non-existent todo ID and verifying that the system handles the error gracefully with appropriate feedback.

**Acceptance Scenarios**:

1. **Given** user enters a non-existent todo ID, **When** they attempt to mark complete/incomplete, **Then** an error message is displayed and the user can try again

---

### User Story 3 - Automatic Toggle (Priority: P3)

A user wants to simply toggle the current status of a todo without specifying the new status explicitly. The system automatically switches the status from complete to incomplete or vice versa.

**Why this priority**: Provides a convenient shortcut for users who just want to flip the current status.

**Independent Test**: Can be tested by selecting the toggle option and verifying that the todo's status is flipped from its current state.

**Acceptance Scenarios**:

1. **Given** a todo exists with status "Incomplete", **When** user selects automatic toggle, **Then** the todo's status is updated to "Complete"
2. **Given** a todo exists with status "Complete", **When** user selects automatic toggle, **Then** the todo's status is updated to "Incomplete"

---

### Edge Cases

- What happens when no todos exist in memory?
- How does system handle invalid status input when explicit status is required?
- What occurs when user cancels the operation after entering the ID?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to update the completion status of an existing todo item in memory
- **FR-002**: System MUST validate that the provided Todo ID exists before attempting to update status
- **FR-003**: Users MUST be able to mark a todo as either Complete or Incomplete
- **FR-004**: System MUST update the updated_at timestamp when the completion status changes
- **FR-005**: System MUST display appropriate success or error messages based on the operation outcome
- **FR-006**: System MUST return the user to the main menu after the operation completes
- **FR-007**: System MUST only modify the selected todo's status without affecting other todos (batch operations are out of scope for this feature)
- **FR-008**: System MUST provide an automatic toggle option that flips the current status from complete to incomplete or vice versa

### Key Entities

- **Todo**: Represents a task item with attributes including ID, title, description, completion status, created_at, and updated_at timestamp
- **Todo Status**: Represents the completion state which can be either Complete or Incomplete

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully update the completion status of any existing todo in under 30 seconds
- **SC-002**: System handles invalid todo IDs gracefully with appropriate error feedback 100% of the time
- **SC-003**: 95% of users successfully complete the status update operation on their first attempt
- **SC-004**: The updated_at timestamp is accurately updated for all successful status changes 100% of the time