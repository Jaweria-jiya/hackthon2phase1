# Implementation Plan: Phase I - In-Memory Python Console Todo App

**Branch**: `1-console-todo-app` | **Date**: 2026-01-06 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/1-console-todo-app/spec.md`

## Summary

Implement a clean, in-memory, console-based Todo application in Python using layered architecture (Presentation → Application → Domain → Infrastructure). The app provides five core features: create, list, update, delete, and complete todos. Architecture is designed for progressive evolution to web, AI, and cloud phases without rewriting domain logic.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: standard library only (no external deps)
**Storage**: In-memory only (Python list/dict structures)
**Testing**: pytest (NEEDS CLARIFICATION - verify in Phase 0)
**Target Platform**: Console/terminal (any OS with Python 3.11+)
**Project Type**: single (monolithic Python application)
**Performance Goals**: <100ms p95 for all operations; <10MB memory footprint
**Constraints**: No persistence beyond runtime; no external dependencies
**Scale/Scope**: 5 core features; single user console application

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Progressive Architecture

**Gate**: Each phase must build cleanly on the previous one without requiring refactoring.

**Compliance Check**:
- ✅ Layered architecture allows clean separation between presentation, application, domain, and infrastructure
- ✅ Repository interface (`TodoRepository`) can be swapped for database implementation in Phase II
- ✅ Application layer (`todo_service.py`) coordinates between UI and domain, reusable in Phase III AI integration
- ✅ Domain models and rules remain unchanged across all phases
- ✅ Infrastructure layer is isolated, replacement in Phase II only requires new repository implementation

**Result**: ✅ PASS - Architecture supports progressive phase transitions

### Simplicity First

**Gate**: Start with the simplest viable implementation.

**Compliance Check**:
- ✅ In-memory storage (no database complexity)
- ✅ No external dependencies (standard library only)
- ✅ Console UI (no web framework complexity)
- ✅ Clear separation without over-abstraction
- ✅ No premature optimization or unnecessary patterns

**Result**: ✅ PASS - Simplest viable implementation chosen

### Production Readiness

**Gate**: Every phase must be production-grade, not "just a prototype".

**Compliance Check**:
- ✅ Proper error handling at all layers
- ✅ Clean code structure and naming conventions
- ✅ Input validation and user feedback
- ✅ Module organization follows Python best practices
- ⚠️ NEEDS CLARIFICATION: Logging, type hints, docstrings (to be addressed in Phase 0)

**Result**: ✅ PASS with minor clarifications needed in Phase 0

### AI-Native Design

**Gate**: Design features that leverage AI capabilities intentionally.

**Compliance Check**:
- ✅ Application layer provides clean API for future AI agent integration
- ✅ Domain rules encapsulate business logic that AI can reason about
- ✅ Service methods (`add_todo`, `list_todos`, etc.) are natural language-friendly
- ⚠️ AI features not implemented in Phase I (expected - Phase III)

**Result**: ✅ PASS - Architecture prepared for AI integration in Phase III

### Maintainability

**Gate**: Maintain clean code, modular structure, and extensibility.

**Compliance Check**:
- ✅ Clear folder structure with logical separation
- ✅ Consistent naming conventions
- ✅ Four-layer architecture provides clear boundaries
- ✅ Repository pattern allows storage abstraction
- ⚠️ NEEDS CLARIFICATION: Testing strategy, docstrings, type hints (to be addressed in Phase 0)

**Result**: ✅ PASS with minor clarifications needed in Phase 0

**Overall Constitution Check**: ✅ PASS with Phase 0 research items

## Project Structure

### Documentation (this feature)

```text
specs/1-console-todo-app/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (none for console app)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
todo_app/
├── main.py                     # Application entry point
├── __init__.py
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
├── utils/
│   ├── __init__.py
│   └── styling.py              # Colors, symbols, formatting helpers
│
└── tests/
    ├── __init__.py
    ├── test_models.py          # Domain model tests
    ├── test_rules.py           # Business rules tests
    ├── test_repo.py            # Repository tests
    └── test_service.py         # Service layer tests
```

**Structure Decision**: Single-project structure under `todo_app/` with clear four-layer separation. Tests co-located with source for discoverability. This structure aligns with the provided architecture and supports phase transitions.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | All constitution gates passed with minor clarifications needed |

## Phase 0: Research Questions

Based on Technical Context and Constitution Check, research the following:

1. **Testing Strategy**: Should we use `pytest` or standard library `unittest`? What's the standard for simple Python console apps?
2. **Type Hints**: Should we use Python type hints throughout? What's the best practice for Python 3.11+?
3. **Color Libraries**: Should we use a library like `colorama` or ANSI escape codes directly?
4. **Input Validation**: Best practices for console input validation in Python (e.g., `input()`, validation patterns)
5. **Logging**: Should we add logging for a simple console app? What level of observability?

## Phase 1: Design Artifacts

After Phase 0 research, generate:
- `data-model.md` - Todo entity, validation rules, state transitions
- `quickstart.md` - How to run the app, basic usage
- `contracts/` - No external API contracts for console app (empty or README)

## Phase 2: Implementation Tasks

To be generated by `/sp.tasks` command after Phase 1 design is complete.

## Architectural Decisions

1. **Repository Pattern**: Chosen to enable easy replacement of storage in Phase II (in-memory → database)
2. **Service Layer Pattern**: Chosen to coordinate between UI and domain, providing natural language API for Phase III AI integration
3. **Four-Layer Architecture**: Chosen for clear separation and phase transitions without refactoring
4. **In-Memory Storage**: Chosen for Phase I simplicity; can be swapped without affecting domain logic

## Extensibility Plan

**Phase II (Web App)**:
- Replace `memory_repo.py` with `database_repo.py` (SQLModel + PostgreSQL)
- Create FastAPI endpoints that call `todo_service.py` methods
- Domain layer (`models.py`, `rules.py`) remains unchanged
- Console UI becomes separate Next.js frontend

**Phase III (AI Agent)**:
- AI agent interacts directly with `todo_service.py` methods
- No changes needed to domain or infrastructure layers
- Console UI or Web UI remains as human interface

**Phase IV/V (Cloud)**:
- Containerize entire application
- Add observability and scaling
- Core application logic unchanged

## Completion Definition

Phase I is complete when:
- ✅ All 5 features (add, list, update, delete, complete) work correctly
- ✅ Console UI is clear, colorful, and intuitive
- ✅ Code follows clean architecture principles
- ✅ No persistence beyond runtime exists
- ✅ Tests demonstrate core functionality
- ✅ Project is ready for Phase II extension
- ✅ Documentation complete (README, quickstart)
