---
id: 1
title: Create Todo Constitution
stage: constitution
date: 2026-01-01
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: Claude Code
command: sp.constitution
labels: [constitution,spec-driven-development,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```text
📜 Project Constitution

Todo In-Memory Python Console Application

1. Purpose of This Constitution

This constitution defines the non-negotiable rules, principles, and constraints governing the design, development, and evolution of this project.

All specifications, code, tooling decisions, and AI-assisted development must comply with this constitution.

If any conflict arises:

Constitution > Specs > Code

2. Project Vision

The goal of this project is to build a clean, reliable, and user-friendly in-memory Todo application that runs entirely in the terminal.

The application must:

Be easy to understand for users

Be easy to maintain for developers

Be built using Spec-Driven Development

Demonstrate professional Python project structure

3. Core Development Philosophy
3.1 Spec-Driven Development (SDD)

No feature is implemented without a written specification

Code is written only after the spec is approved

Specs describe behavior, not implementation

Specs must include:

Inputs

Outputs

Success cases

Failure cases

If behavior is unclear, the spec is incomplete.

3.2 In-Memory First Principle

All todos exist only in memory

No database, file storage, or persistence is allowed

When the program exits, all data is lost by design

This constraint must never be violated.

4. Functional Scope (Fixed)

The application must implement exactly these 5 core features:

Add Todo

View Todos

Update Todo

Delete Todo

Mark Todo as Complete / Incomplete

No extra features are allowed unless added through a new spec.

5. Non-Functional Requirements
5.1 Console User Interface

The application runs entirely in the terminal

Menus must be:

Clear

Number-based

Easy to understand for non-technical users

Each action must give clear feedback (success or error)

The UI must guide the user step-by-step

Confusing terminal output is considered a bug.

5.2 Clean Code Standards

All Python code must follow:

Single Responsibility Principle

Meaningful variable and function names

No long functions (prefer small, readable functions)

Clear separation between:

UI logic

Business logic

Data models

No "quick hacks" are allowed.

6. Project Structure Rules

The project must follow this structure:

todo-app/
│
├── constitution.md
├── README.md
├── CLAUDE.md
├── pyproject.toml
│
├── specs/
│   ├── 001-add-todo.md
│   ├── 002-view-todos.md
│   ├── 003-update-todo.md
│   ├── 004-delete-todo.md
│   └── 005-mark-complete.md
│
└── src/
    ├── main.py
    ├── models/
    │   └── todo.py
    ├── services/
    │   └── todo_service.py
    └── ui/
        └── console_ui.py


Violating this structure requires a spec change.

7. Dependency & Environment Rules
7.1 Virtual Environment Only

All dependencies must be installed inside a virtual environment

No global installations are allowed

uv must be used for:

Environment management

Dependency installation

Running the application

If a dependency is not in pyproject.toml, it does not exist.

7.2 Python Version

Python 3.13 or higher is mandatory

Code must not rely on deprecated features

8. Error Handling Rules

The application must never crash due to user input

All invalid inputs must be handled gracefully

Error messages must be:

Human-readable

Actionable

Polite

Silently failing is forbidden.

9. Claude Code & Spec-Kit Plus Usage

Claude Code is used strictly as a spec-driven assistant

Claude must:

Read the constitution

Follow existing specs

Never introduce undocumented behavior

Spec-Kit Plus is the source of truth for:

Spec history

Feature evolution

AI suggestions that violate specs or constitution must be rejected.

10. Documentation Rules
README.md must include:

Project overview

Setup instructions using uv

How to run the app

Example terminal usage

CLAUDE.md must include:

How Claude should behave in this project

Spec-first instruction

Rules Claude must not violate

11. Change Management

Any new fe
```

## Response snapshot

The Todo In-Memory Python Console Application Constitution has been created with the following key elements:

- Core Principles including Spec-Driven Development (SDD), In-Memory First Principle, Clean Code Standards, Console User Interface requirements, Error Handling, and Project Structure Compliance
- Functional Scope defining the 5 core features: Add Todo, View Todos, Update Todo, Delete Todo, Mark Todo as Complete/Incomplete
- Dependency & Environment Rules specifying virtual environment usage with uv and Python 3.13+ requirement
- Development Workflow requirements for Claude Code usage
- Documentation Requirements for README.md and CLAUDE.md
- Governance section establishing the constitution as the highest authority in case of conflicts

The constitution file has been created at .specify/memory/constitution.md with version 1.0.0, ratified on 2026-01-01.

## Outcome

- ✅ Impact: Created initial project constitution establishing governance rules and principles
- 🧪 Tests: No tests applicable for constitution creation
- 📁 Files: Updated .specify/memory/constitution.md with complete constitution content
- 🔁 Next prompts: Proceed with creating feature specifications based on this constitution
- 🧠 Reflection: The constitution establishes clear boundaries and principles for the todo application development, ensuring spec-driven approach and in-memory constraints are maintained.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - Constitution follows all required principles and structure
- Prompt variant (if applicable): Initial constitution creation
- Next experiment (smallest change to try): Create the first feature specification (Add Todo) following the constitution guidelines