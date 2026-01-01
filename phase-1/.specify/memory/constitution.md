<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0 (major update)
- Modified sections: Complete rewrite of constitution content
- Added sections: Authority & Precedence, System Overview, Explicitly Excluded Scope, etc.
- Removed sections: Previous principles structure
- Templates requiring updates: ✅ updated
- Follow-up TODOs: None
-->

# Todo In-Memory Python Console Application Constitution

## Authority & Precedence

This constitution is the highest authority in this project.

All work must follow this order of precedence:

Constitution
→ Feature Specs
→ Plans
→ Tasks
→ Implementation

If any conflict exists:

The Constitution always wins.

## Project Purpose

The purpose of this project is to build a command-line Todo application that demonstrates:

Spec-Driven Development

Clean Python project structure

Proper use of Claude Code and Spec-Kit Plus

Clear separation between specification and implementation

This project is educational, demonstrative, and evaluative in nature.

## System Overview (System-Level Definition)

The system is a terminal-based, in-memory Todo application.

Core characteristics:

Runs only in the terminal

Stores all data in memory

No persistence of data

Menu-driven user interaction

Single-user system

There are no external systems involved.

## Functional Scope (Fixed & Closed)

The system supports exactly five (5) features:

Add Todo

View Todos

Update Todo

Delete Todo

Mark Todo as Complete / Incomplete

No additional features are allowed unless introduced through a new feature spec.

## Explicitly Excluded Scope

The following are not allowed in this project:

Database storage

File persistence

Network connectivity

User authentication

Multi-user support

External API integrations

GUI interfaces

## Data Model Constraints

All data exists only in memory.

When the program exits, all data is lost by design.

No serialization to disk is permitted.

No caching mechanisms that persist beyond runtime.

## Technical Architecture

The application is built in Python 3.13 or higher.

Uses only standard library and explicitly declared dependencies.

No external frameworks beyond what's specified in pyproject.toml.

Follows the prescribed project structure.

## Implementation Rules

Code follows the Single Responsibility Principle.

Functions are small and focused (no more than 20 lines).

Clear separation between UI, business logic, and data models.

No global variables or state outside of the defined architecture.

## Error Handling Requirements

All user inputs must be validated.

All error conditions must be handled gracefully.

Error messages must be human-readable and actionable.

The application must never crash due to invalid input.

## UI/UX Requirements

The interface runs entirely in the terminal.

Menus are clear, numbered, and intuitive.

Each action provides clear success or error feedback.

The user is guided step-by-step through operations.

## Testing Standards

All code must have corresponding tests.

Tests follow the red-green-refactor cycle.

Edge cases must be explicitly tested.

No code is merged without passing tests.

## Documentation Requirements

README.md must include:

Project description

Setup instructions using uv

How to run the app

Example terminal usage

CLAUDE.md must include:

Instructions for Claude Code

Spec-first behavior

Prohibited actions

## Change Management

Any behavior change requires:

Updating the relevant feature spec

Silent code changes are forbidden

Specs are versioned through history, not overwritten silently

## Final Declaration

This project is spec-first, rule-driven, and intentionally constrained.

If the code works but violates this constitution:

The code is wrong.

## Governance

This constitution is the authoritative source for all project decisions. It supersedes any other guidance or instruction. Amendments require explicit documentation and approval following the same spec-driven process.

✅ Constitution Status: Active · Enforced · Authoritative

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01