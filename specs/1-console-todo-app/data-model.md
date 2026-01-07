# Data Model: Phase I - In-Memory Python Console Todo App

**Feature**: 1-console-todo-app
**Phase**: Phase I
**Last Updated**: 2026-01-06

## Overview

This document defines the core data model for the Todo application, including entities, validation rules, state transitions, and relationships.

## Entities

### Todo

**Description**: Represents a single task/todo item in the application.

**Location**: `todo_app/domain/models.py`

**Fields**:

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `int` | Unique identifier for the todo | Auto-generated, > 0 |
| `title` | `str` | Title/name of the todo | Required, non-empty, 1-200 chars |
| `description` | `Optional[str]` | Detailed description of the todo | Optional, max 500 chars if provided |
| `completed` | `bool` | Completion status | False by default |

**Type Definition**:

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Todo:
    """Represents a single task/todo item."""

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
```

**Design Choice**: Using `dataclass` provides:
- Auto-generated `__init__`, `__repr__`, `__eq__`
- Immutable by default (can add `frozen=True` if needed)
- Type hints built-in
- Simpler than custom class

---

## Validation Rules

### Title Validation

**Location**: `todo_app/domain/rules.py`

**Rules**:

1. **Non-empty**: Title cannot be empty or whitespace-only
2. **Length**: 1-200 characters
3. **Type**: Must be string

**Implementation**:

```python
def validate_title(title: str) -> None:
    """Validate todo title.

    Args:
        title: The title to validate.

    Raises:
        ValueError: If title is invalid.
    """
    if not isinstance(title, str):
        raise ValueError("Title must be a string")

    if not title or not title.strip():
        raise ValueError("Title cannot be empty")

    if len(title.strip()) < 1:
        raise ValueError("Title must be at least 1 character")

    if len(title) > 200:
        raise ValueError("Title too long (max 200 characters)")
```

---

### Description Validation

**Location**: `todo_app/domain/rules.py`

**Rules**:

1. **Optional**: Can be `None`
2. **Length**: Max 500 characters if provided
3. **Type**: Must be string or `None`

**Implementation**:

```python
def validate_description(description: Optional[str]) -> None:
    """Validate todo description.

    Args:
        description: The description to validate.

    Raises:
        ValueError: If description is invalid.
    """
    if description is None:
        return

    if not isinstance(description, str):
        raise ValueError("Description must be a string")

    if len(description) > 500:
        raise ValueError("Description too long (max 500 characters)")
```

---

## State Transitions

### Todo Status Transition

**States**:
- `pending` (`completed = False`)
- `completed` (`completed = True`)

**Transitions**:

| From State | To State | Trigger | Reversible |
|------------|----------|---------|------------|
| pending | completed | User marks as complete | ✅ Yes (can unmark) |
| completed | pending | User marks as incomplete | ✅ Yes (can remark) |

**Implementation**:

```python
def mark_completed(todo: Todo, completed: bool = True) -> Todo:
    """Mark todo as completed or incomplete.

    Args:
        todo: The todo to update.
        completed: True to mark complete, False to mark incomplete.

    Returns:
        Updated Todo object.
    """
    todo.completed = completed
    return todo
```

**Design Choice**: Reversible transitions allow users to correct mistakes. No restriction on toggling between states.

---

## Update Operations

### Update Todo

**Location**: `todo_app/domain/rules.py`

**Rules**:

1. **ID immutable**: Cannot change todo ID
2. **Title**: Validate new title (if changed)
3. **Description**: Validate new description (if changed)

**Implementation**:

```python
def update_todo(todo: Todo, new_title: Optional[str] = None,
                new_description: Optional[str] = None) -> Todo:
    """Update todo title and/or description.

    Args:
        todo: The todo to update.
        new_title: New title (None to keep current).
        new_description: New description (None to keep current).

    Returns:
        Updated Todo object.

    Raises:
        ValueError: If new title is invalid.
    """
    if new_title is not None:
        validate_title(new_title)
        todo.title = new_title

    if new_description is not None:
        validate_description(new_description)
        todo.description = new_description

    return todo
```

---

## Repository Interface

### TodoRepository (Abstract)

**Location**: `todo_app/infrastructure/memory_repo.py`

**Purpose**: Define storage contract for todos.

**Methods**:

| Method | Signature | Description | Returns | Raises |
|--------|-----------|-------------|---------|--------|
| `add` | `add(todo: Todo) -> None` | Add new todo to storage | `None` | ValueError if ID exists |
| `get_all` | `get_all() -> List[Todo]` | Get all todos | List of all todos | None |
| `get_by_id` | `get_by_id(id: int) -> Optional[Todo]` | Get todo by ID | Todo or None | None |
| `update` | `update(todo: Todo) -> None` | Update existing todo | `None` | ValueError if ID not found |
| `delete` | `delete(id: int) -> None` | Delete todo by ID | `None` | ValueError if ID not found |

**Interface Definition**:

```python
from typing import List, Optional
from abc import ABC, abstractmethod
from todo_app.domain.models import Todo

class TodoRepository(ABC):
    """Abstract repository for Todo storage."""

    @abstractmethod
    def add(self, todo: Todo) -> None:
        """Add a new todo."""
        pass

    @abstractmethod
    def get_all(self) -> List[Todo]:
        """Get all todos."""
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> Optional[Todo]:
        """Get todo by ID."""
        pass

    @abstractmethod
    def update(self, todo: Todo) -> None:
        """Update existing todo."""
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        """Delete todo by ID."""
        pass
```

**Design Choice**: Abstract base class allows:
- Clear contract for storage operations
- Easy swapping of implementations (in-memory → database in Phase II)
- Type safety with method signatures
- Testability through mocking

---

## Implementation: In-Memory Repository

**Location**: `todo_app/infrastructure/memory_repo.py`

**Storage**: Python list or dictionary

**Implementation**:

```python
from typing import List, Optional
from todo_app.domain.models import Todo
from todo_app.infrastructure.memory_repo import TodoRepository

class MemoryTodoRepository(TodoRepository):
    """In-memory implementation of TodoRepository."""

    def __init__(self) -> None:
        """Initialize with empty storage."""
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def add(self, todo: Todo) -> None:
        """Add a new todo."""
        if todo.id != self._next_id:
            raise ValueError("Todo ID must be auto-generated")
        self._todos.append(todo)
        self._next_id += 1

    def get_all(self) -> List[Todo]:
        """Get all todos."""
        return list(self._todos)  # Return copy

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Get todo by ID."""
        for todo in self._todos:
            if todo.id == id:
                return todo
        return None

    def update(self, todo: Todo) -> None:
        """Update existing todo."""
        for i, existing in enumerate(self._todos):
            if existing.id == todo.id:
                self._todos[i] = todo
                return
        raise ValueError(f"Todo with ID {todo.id} not found")

    def delete(self, id: int) -> None:
        """Delete todo by ID."""
        for i, todo in enumerate(self._todos):
            if todo.id == id:
                self._todos.pop(i)
                return
        raise ValueError(f"Todo with ID {id} not found")
```

**Design Choice**: List-based storage with auto-incrementing IDs provides:
- Simple implementation for Phase I
- O(n) lookup/delete (acceptable for small single-user app)
- Can be optimized with dictionary in future if needed
- Clear separation between repository interface and implementation

---

## Service Layer Interface

### TodoService

**Location**: `todo_app/application/todo_service.py`

**Purpose**: Orchestrate business logic for user actions.

**Methods**:

| Method | Signature | Description | Returns | Raises |
|--------|-----------|-------------|---------|--------|
| `add_todo` | `add_todo(title: str, description: Optional[str]) -> Todo` | Create new todo | Created Todo | ValueError if invalid |
| `list_todos` | `list_todos() -> List[Todo]` | Get all todos | List of todos | None |
| `update_todo` | `update_todo(id: int, new_title: Optional[str], new_description: Optional[str]) -> Todo` | Update todo | Updated Todo | ValueError if invalid/ID not found |
| `delete_todo` | `delete_todo(id: int) -> None` | Delete todo | None | ValueError if ID not found |
| `complete_todo` | `complete_todo(id: int, completed: bool) -> Todo` | Set completion status | Updated Todo | ValueError if ID not found |

**Design Choice**: Service layer coordinates between repository and domain rules, providing clean API for UI and future AI integration.

---

## Relationships

### Entity Relationships

**Todo**: Standalone entity with no relationships in Phase I.

**Future Phases**:
- Phase II: May add categories, tags, due dates
- Phase III: AI may group todos by similarity or context

---

## Data Model Summary

| Entity | Fields | Validation | Storage |
|--------|--------|------------|---------|
| Todo | id, title, description, completed | Title: 1-200 chars, non-empty<br>Description: 0-500 chars, optional | In-memory list |

**Total Entities**: 1
**Total Relationships**: 0
**Storage**: In-memory (Python list)
**Persistence**: None (clears on exit)

---

## Type Safety

All functions use Python type hints:

- `int` for IDs and flags
- `str` for text fields
- `bool` for status
- `Optional[str]` for optional text
- `List[Todo]` for collections
- `None` for void returns

**Benefits**:
- IDE autocomplete and error detection
- Clear contracts between layers
- Easier refactoring
- Documentation as code

---

## Testing Strategy

**Unit Tests** (`tests/test_models.py`):
- Create Todo with valid data
- Reject Todo with invalid title
- Reject Todo with invalid description
- Test state transitions (pending ↔ completed)

**Integration Tests** (`tests/test_repo.py`):
- Add, retrieve, update, delete todos
- Auto-incrementing IDs
- Error handling for non-existent IDs

**Service Tests** (`tests/test_service.py`):
- Coordinate repository and domain rules
- Return correct results
- Handle validation errors

---

## Phase Evolution

**Phase I → Phase II**:
- Todo entity remains unchanged
- Repository interface unchanged
- `MemoryTodoRepository` → `DatabaseTodoRepository`
- Add relationship fields (categories, tags)

**Phase II → Phase III**:
- Todo entity remains unchanged
- Repository interface unchanged
- Service layer used by AI agent
- Add AI-relevant fields (embedding, context)

**Phase III → Phase IV/V**:
- Todo entity remains unchanged
- Repository interface unchanged
- Service layer unchanged
- Infrastructure scales (caching, distribution)

---

## References

- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Python typing module](https://docs.python.org/3/library/typing.html)
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)
- [PEP 8 - Style Guide](https://peps.python.org/pep-0008/)
