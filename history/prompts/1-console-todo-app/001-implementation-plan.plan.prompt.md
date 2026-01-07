---
id: 001
title: Implementation Plan for Phase I Console Todo App
stage: plan
date: 2026-01-06
surface: agent
model: claude-sonnet-4-5
feature: 1-console-todo-app
branch: 1-console-todo-app
user: unknown
command: /sp.plan
labels: ["architecture","planning","console-app","python"]
links:
  spec: specs/1-console-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-console-todo-app/spec.md
  - specs/1-console-todo-app/plan.md
  - specs/1-console-todo-app/research.md
  - specs/1-console-todo-app/data-model.md
  - specs/1-console-todo-app/quickstart.md
  - specs/1-console-todo-app/contracts/README.md
  - CLAUDE.md
tests:
  - None (planning phase only)
---

## Prompt

Architecture – Phase I: In-Memory Python Console Todo App

Overview:
This phase implements a clean, in-memory, console-based Todo application using Python.
The architecture emphasizes separation of concerns, testability, and a pleasant
terminal user experience while remaining simple and beginner-friendly.

The system is intentionally layered to allow smooth evolution into web, AI,
and cloud-based phases without rewriting core logic.

────────────────────────────────────────
1. High-Level Architecture
────────────────────────────────────────

The application is divided into four logical layers:

1. Presentation Layer (Console UI)
2. Application Layer (User Actions & Flow Control)
3. Domain Layer (Todo Logic & Rules)
4. Infrastructure Layer (In-Memory Storage)

Data flows strictly downward:
Console UI → Application → Domain → Infrastructure

No layer directly skips another layer.

────────────────────────────────────────
2. Folder Structure
────────────────────────────────────────

todo_app/
│
├── main.py                     # Application entry point
│
├── ui/
│   ├── __init__.py
│   ├── console.py              # Menu rendering & colored output
│   └── prompts.py              # User input helpers & validation
│
├── application/
│   ├── __init__.py
│   └── todo_service.py         # Coordinates user actions
│
├── domain/
│   ├── __init__.py
│   ├── models.py               # Todo entity
│   └── rules.py                # Business rules (status changes, validation)
│
├── infrastructure/
│   ├── __init__.py
│   └── memory_repo.py          # In-memory storage implementation
│
└── utils/
    ├── __init__.py
    └── styling.py              # Colors, symbols, formatting helpers

────────────────────────────────────────
3. Domain Layer (Core Business Logic)
────────────────────────────────────────

Purpose:
- Represents what a Todo *is* and how it behaves
- Contains zero UI or input/output code

Components:

models.py
- Todo
  - id: int
  - title: str
  - description: str (optional)
  - completed: bool

rules.py
- validate_title(title)
- mark_completed(todo)
- update_todo(todo, new_title, new_description)

Responsibilities:
- Ensure todos are always in a valid state
- Define how todos change over time
- No knowledge of how data is stored or displayed

────────────────────────────────────────
4. Infrastructure Layer (In-Memory Storage)
────────────────────────────────────────

Purpose:
- Temporarily store todos during program execution

memory_repo.py
- TodoRepository (in-memory)
  - add(todo)
  - get_all()
  - get_by_id(id)
  - update(todo)
  - delete(id)

Characteristics:
- Uses Python data structures (list/dict)
- Data resets when the app exits
- Can be replaced later with DB-backed repository

────────────────────────────────────────
5. Application Layer (Use Case Orchestration)
────────────────────────────────────────

Purpose:
- Acts as the "brain" connecting UI actions to domain logic

todo_service.py
- add_todo(title, description)
- list_todos()
- update_todo(id, new_title, new_description)
- delete_todo(id)
- complete_todo(id)

Responsibilities:
- Validate user intent
- Call domain rules
- Use repository for persistence
- Return clean results to UI layer

────────────────────────────────────────
6. Presentation Layer (Console UI)
────────────────────────────────────────

Purpose:
- Handle all user interaction
- Display information clearly and beautifully

console.py
- render_main_menu()
- render_todo_list(todos)
- render_success(message)
- render_error(message)

prompts.py
- ask_for_menu_choice()
- ask_for_todo_title()
- ask_for_todo_id()

Characteristics:
- Uses colors and symbols for clarity
- Completed vs pending tasks visually distinct
- No business logic inside UI

────────────────────────────────────────
7. Styling & Visual Design
────────────────────────────────────────

styling.py
- Color constants (SUCCESS, ERROR, WARNING, INFO)
- Symbols (✔, ✘, ➜)
- Header and divider formatting

Goals:
- Non-boring console output
- Easy-to-scan task lists
- Friendly feedback for every action

────────────────────────────────────────
8. Program Flow
────────────────────────────────────────

1. main.py starts the application
2. Console menu is rendered
3. User selects an action
4. Input is validated
5. Application layer executes use case
6. Domain rules enforce correctness
7. Repository stores data in memory
8. UI displays formatted result
9. Loop continues until user exits

────────────────────────────────────────
9. Error Handling Strategy
────────────────────────────────────────

- Invalid input handled gracefully
- No uncaught exceptions reaching the user
- Clear error messages with guidance
- Application continues running after errors

────────────────────────────────────────
10. Extensibility for Future Phases
────────────────────────────────────────

Designed for easy extension to:
- Phase II: Replace memory_repo with database repo
- Phase III: Add AI agent calling application layer
- Phase IV/V: Containerize and orchestrate services

Core domain logic remains unchanged across phases.

────────────────────────────────────────
11. Completion Definition
────────────────────────────────────────

Phase I is considered complete when:
- All 5 basic features work correctly
- Console UI is clear, colorful, and intuitive
- Code follows clean architecture principles
- No persistence beyond runtime exists
- Project is ready for Phase II extension

## Response snapshot

Successfully executed /sp.plan workflow for Phase I - In-Memory Python Console Todo App:

**Generated Artifacts**:
- spec.md - Feature specification with user stories and constraints
- plan.md - Implementation plan with constitution check and architecture decisions
- research.md - Resolved all Phase 0 technical decisions (pytest, type hints, ANSI colors, validation, logging)
- data-model.md - Complete data model including Todo entity, validation rules, state transitions, and repository interface
- quickstart.md - User-friendly setup and usage guide with examples
- contracts/README.md - Internal interface documentation

**Key Decisions**:
- pytest for testing (industry standard, simpler syntax)
- Type hints for public APIs (maintainability, IDE support)
- ANSI escape codes for colors (zero dependencies)
- Validation functions with clear error messages (production-ready)
- Minimal logging (colored print for user feedback)
- Docstrings for public APIs (documentation)

**Constitution Check**: ✅ PASSED all gates (Progressive Architecture, Simplicity First, Production Readiness, AI-Native Design, Maintainability)

**Agent Context Updated**: CLAUDE.md now includes Python 3.11+ + pytest in active technologies with recent changes.

**Phase Status**: Phase 0 (research) and Phase 1 (design) complete. Ready for /sp.tasks to generate implementation tasks.

## Outcome

- ✅ Impact: Established complete architectural foundation for Phase I with all design artifacts created and constitution gates passed
- 🧪 Tests: None (planning phase)
- 📁 Files: 7 files created/modified (spec.md, plan.md, research.md, data-model.md, quickstart.md, contracts/README.md, CLAUDE.md)
- 🔁 Next prompts: Run /sp.tasks to generate implementation tasks
- 🧠 Reflection: Clean four-layer architecture with clear separation enables smooth phase transitions without refactoring

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Constitution check PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to /sp.tasks for task generation
