# Research: Add Todo Feature Implementation

## Overview
This document captures research findings for implementing the Add Todo feature, addressing unknowns and dependencies identified during planning.

## Decision: Project Structure
**Rationale**: The project follows the structure defined in the constitution: separate directories for models, services, and UI components.
**Details**:
- `src/models/todo.py` - Todo data model
- `src/services/todo_service.py` - Business logic for todo operations
- `src/ui/console_ui.py` - Terminal user interface

## Decision: Data Model Implementation
**Rationale**: Following Python dataclass pattern for clean, readable code that aligns with Single Responsibility Principle.
**Alternatives considered**:
- Regular class with __init__
- Named tuple (too rigid)
- Dictionary (no validation)

## Decision: ID Generation Strategy
**Rationale**: Using auto-incrementing integer IDs with thread-safe counter to ensure uniqueness during runtime.
**Alternatives considered**:
- UUID (overkill for in-memory app)
- Timestamp-based (potential collisions)
- Random integers (potential collisions)

## Decision: Timestamp Format
**Rationale**: Using datetime.datetime.now() with ISO format for consistency and readability.
**Alternatives considered**:
- Unix timestamps (less readable)
- Custom format strings (inconsistent)

## Decision: Input Validation Approach
**Rationale**: Using simple string methods (.strip()) to check for empty/whitespace-only titles.
**Alternatives considered**:
- Regular expressions (unnecessary complexity)
- Third-party validation libraries (not needed for simple validation)

## Decision: Error Handling Pattern
**Rationale**: Using while loops with clear error messages to keep user in the input flow without crashing.
**Alternatives considered**:
- Exception handling (overkill for simple validation)
- Separate validation functions (unnecessary complexity)

## Decision: Memory Storage Mechanism
**Rationale**: Using a simple list or dictionary in memory to store Todo objects, with the service layer managing persistence.
**Alternatives considered**:
- Global variables (violates architecture principles)
- Database (violates in-memory constraint)
- File storage (violates in-memory constraint)

## Technology Stack Confirmed
- Python 3.13+ (as required by constitution)
- Standard library only (as required by constitution)
- No external dependencies beyond what's in pyproject.toml