# Research: Phase I - In-Memory Python Console Todo App

**Date**: 2026-01-06
**Feature**: 1-console-todo-app
**Purpose**: Resolve technical decisions and clarify implementation approach

## Research Questions

This document resolves the "NEEDS CLARIFICATION" items from the plan's Technical Context and Constitution Check.

---

## 1. Testing Strategy

### Question: Should we use `pytest` or standard library `unittest` for testing?

### Decision: Use `pytest`

**Rationale**:
- **Simpler syntax**: `pytest` uses plain `assert` statements without boilerplate like `self.assertEqual()`
- **Better fixtures**: Built-in fixture system for test setup/teardown
- **Powerful assertions**: More informative failure messages
- **Plugin ecosystem**: Extensive plugins for coverage, mocking, async testing
- **Industry standard**: Most modern Python projects use pytest
- **Constitution alignment**: Production-grade quality requires industry-standard tools

**Alternatives Considered**:
- `unittest` (standard library): Built-in, no dependency, but verbose and less feature-rich

**Reference**:
- pytest is the de facto standard for Python testing in 2025+
- Simplicity-first principle favors pytest's cleaner test syntax

---

## 2. Type Hints Strategy

### Question: Should we use Python type hints throughout?

### Decision: Use Python type hints for all public APIs

**Rationale**:
- **Python 3.11+**: Full typing support with modern syntax
- **IDE support**: Better autocomplete and error detection in VS Code, PyCharm
- **Documentation**: Types serve as inline documentation
- **Phase readiness**: Type hints make Phase II (web API) easier with automatic OpenAPI generation
- **Maintainability**: Clear contracts between layers
- **Constitution alignment**: Maintainability requires clear interfaces

**Implementation Approach**:
- Type hint all function signatures (parameters and return types)
- Use `typing` module for complex types (List, Optional, etc.)
- Add `from __future__ import annotations` at top of files for forward references
- Keep it simple - avoid over-annotating internal implementation details

**Alternatives Considered**:
- No type hints: Simpler but less maintainable and harder to scale
- Type checker (mypy): Overkill for Phase I, can add later if needed

---

## 3. Color Output Strategy

### Question: Should we use a library like `colorama` or ANSI escape codes directly?

### Decision: Use ANSI escape codes directly

**Rationale**:
- **Zero dependencies**: Aligns with "no external dependencies" constraint
- **Simple**: Only need 4-6 colors (SUCCESS, ERROR, WARNING, INFO)
- **Cross-platform**: Modern terminals support ANSI escape codes on Windows, macOS, Linux
- **Phase I scope**: Simple app doesn't need colorama's Windows legacy terminal support
- **Constitution alignment**: Simplicity-first principle

**Implementation Approach**:
- Define color constants in `utils/styling.py`
- Use ANSI escape codes like `\033[92m` (green), `\033[91m` (red), `\033[0m` (reset)
- Add fallback to plain text if terminal doesn't support colors (optional)

**Color Palette**:
- SUCCESS: Green (`\033[92m`)
- ERROR: Red (`\033[91m`)
- WARNING: Yellow (`\033[93m`)
- INFO: Blue (`\033[94m`)
- RESET: `\033[0m`

**Alternatives Considered**:
- `colorama`: Better cross-platform support for legacy Windows, but adds dependency
- `rich`: Powerful TUI library, but overkill for simple app

---

## 4. Input Validation Strategy

### Question: Best practices for console input validation in Python?

### Decision: Use validation functions with clear error messages

**Rationale**:
- **Defensive coding**: Validate at system boundaries (console input)
- **User experience**: Clear error messages guide users to correct input
- **Production readiness**: Never trust user input
- **Constitution alignment**: Production-grade quality requires proper validation

**Implementation Approach**:

1. **Validation Functions**:
   ```python
   def validate_title(title: str) -> None:
       if not title or not title.strip():
           raise ValueError("Title cannot be empty")
       if len(title) > 200:
           raise ValueError("Title too long (max 200 characters)")
   ```

2. **Input Helpers** (`ui/prompts.py`):
   - `ask_for_menu_choice(options: List[str]) -> str`
   - `ask_for_todo_title() -> str`
   - `ask_for_todo_description() -> Optional[str]`
   - `ask_for_todo_id(todos: List[Todo]) -> int`

3. **Error Handling Pattern**:
   ```python
   while True:
       try:
           title = ask_for_todo_title()
           validate_title(title)
           break
       except ValueError as e:
           render_error(str(e))
   ```

4. **Validation Rules**:
   - Title: Required, non-empty, max 200 chars
   - Description: Optional, max 500 chars
   - ID: Must exist in repository
   - Menu choice: Must be valid option

**Alternatives Considered**:
- `prompt_toolkit`: Rich input library, but adds dependency
- `click`: CLI framework, but overkill for simple app

---

## 5. Logging Strategy

### Question: Should we add logging for a simple console app?

### Decision: Minimal logging - use colored print for user feedback

**Rationale**:
- **Simple app**: Console UI provides immediate feedback to user
- **Phase I scope**: No backend, no distributed system, no need for observability
- **Production readiness**: Errors are shown to user via UI, not logged
- **Simplicity-first**: Print statements with colors are sufficient
- **Future phases**: Can add logging in Phase II (web) or Phase III (cloud)

**Implementation Approach**:

1. **User Feedback** (via `ui/console.py`):
   - `render_success(message)` - Green text
   - `render_error(message)` - Red text
   - `render_warning(message)` - Yellow text
   - `render_info(message)` - Blue text

2. **No internal logging**: Print directly to console for immediate feedback

3. **Future extension**: If logging needed in later phases, use Python's `logging` module

**Alternatives Considered**:
- Python `logging` module: Good for production systems, but adds complexity for Phase I
- Structured logging: Overkill for simple console app

---

## 6. Docstrings Strategy

### Question: Should we add docstrings to all functions and classes?

### Decision: Add docstrings to public APIs and complex functions

**Rationale**:
- **Documentation**: Docstrings serve as inline documentation
- **IDE support**: VS Code/PyCharm show docstrings on hover
- **Maintainability**: Helps other developers understand code
- **Production readiness**: Industry-standard practice
- **Constitution alignment**: Maintainability requires clear code

**Implementation Approach**:

1. **Docstring Format**: Use Google-style or reStructuredText (choose one)
   ```python
   def add_todo(title: str, description: Optional[str] = None) -> Todo:
       """Add a new todo to the repository.

       Args:
           title: The todo title (required, non-empty).
           description: Optional todo description.

       Returns:
           The created Todo object.

       Raises:
           ValueError: If title is invalid.
       """
   ```

2. **Scope**:
   - All public functions and classes
   - Complex private functions (non-obvious logic)
   - Module-level docstrings for each file

3. **Skip**:
   - Simple getters/setters
   - One-line private functions with clear names

---

## 7. Code Style Strategy

### Question: Python code style best practices?

### Decision: Follow PEP 8 with `black` formatter (optional)

**Rationale**:
- **PEP 8**: Python's official style guide
- **Consistency**: Industry standard for Python code
- **Maintainability**: Familiar patterns for all Python developers
- **Constitution alignment**: Maintainability requires consistent style

**Implementation Approach**:

1. **Follow PEP 8**:
   - 4-space indentation
   - Snake_case for variables/functions
   - PascalCase for classes
   - MAX_LINE_LENGTH = 88 (black default)

2. **Naming Conventions**:
   - Classes: `Todo`, `TodoRepository`, `TodoService`
   - Functions: `add_todo`, `validate_title`
   - Variables: `todo_list`, `is_completed`
   - Constants: `MAX_TITLE_LENGTH`, `SUCCESS_COLOR`

3. **Imports**: Organize by stdlib, third-party, local

**Alternatives Considered**:
- `black` formatter: Automatic formatting, but adds tooling complexity
- `flake8`/`ruff`: Linting, but can add friction during development

---

## Summary of Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Testing | pytest | Industry standard, simpler syntax, better features |
| Type Hints | Yes, for public APIs | Better IDE support, documentation, maintainability |
| Colors | ANSI escape codes | Zero dependencies, simple, cross-platform |
| Input Validation | Validation functions with error messages | Defensive coding, good UX, production-ready |
| Logging | Minimal - colored print | Simple app, immediate feedback sufficient |
| Docstrings | For public APIs | Documentation, maintainability, industry standard |
| Code Style | PEP 8 | Consistency, familiarity, maintainability |

## Technical Context Update

After research, update Technical Context in plan.md:

```yaml
Language/Version: Python 3.11+
Primary Dependencies: pytest (dev dependency only)
Storage: In-memory only (Python list/dict structures)
Testing: pytest
Target Platform: Console/terminal (any OS with Python 3.11+)
Project Type: single (monolithic Python application)
Performance Goals: <100ms p95 for all operations; <10MB memory footprint
Constraints: No persistence beyond runtime; pytest only dev dependency
Scale/Scope: 5 core features; single user console application
```

## Constitution Re-Check

After research decisions:
- ✅ Progressive Architecture: Clean layering maintained
- ✅ Simplicity First: Minimal dependencies (pytest only)
- ✅ Production Readiness: pytest, type hints, validation, docstrings
- ✅ AI-Native Design: Clean API for Phase III
- ✅ Maintainability: Type hints, docstrings, PEP 8 style

**Result**: All gates pass. Proceed to Phase 1.
