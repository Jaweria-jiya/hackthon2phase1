# API Contracts: Phase I - Console Application

**Feature**: 1-console-todo-app
**Phase**: Phase I

## Overview

This directory contains API contracts and interface definitions. For a console application with no external APIs, this directory serves as documentation for internal interfaces.

## Phase I Console App

### No External APIs

Phase I is a console-based application with no external network APIs. The contracts documented here are internal interfaces between layers.

### Internal Interface: TodoRepository

**Location**: `todo_app/infrastructure/memory_repo.py`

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

### Internal Interface: TodoService

**Location**: `todo_app/application/todo_service.py`

```python
from typing import List, Optional
from todo_app.domain.models import Todo

class TodoService:
    """Service layer for todo operations."""

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """Add a new todo."""
        pass

    def list_todos(self) -> List[Todo]:
        """List all todos."""
        pass

    def update_todo(self, id: int, new_title: Optional[str] = None,
                    new_description: Optional[str] = None) -> Todo:
        """Update an existing todo."""
        pass

    def delete_todo(self, id: int) -> None:
        """Delete a todo."""
        pass

    def complete_todo(self, id: int, completed: bool = True) -> Todo:
        """Mark todo as completed or incomplete."""
        pass
```

## Future Phases

### Phase II: REST API Contracts

When the application transitions to a web-based API in Phase II, this directory will contain:

- OpenAPI/Swagger specification
- REST endpoint documentation
- Request/response schemas
- Error response formats

### Phase III: AI Agent Contracts

In Phase III, contracts for AI agent integration will be documented here:

- Agent API specifications
- Tool definitions for AI
- Context schemas
- Guardrail specifications

## Summary

**Current State**: Internal interfaces documented
**Future**: External API contracts (Phase II+)
