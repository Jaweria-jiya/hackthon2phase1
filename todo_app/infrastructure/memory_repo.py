"""In-memory repository implementation for Todo storage."""

from abc import ABC, abstractmethod
from typing import List, Optional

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


class MemoryTodoRepository(TodoRepository):
    """In-memory implementation of TodoRepository."""

    def __init__(self) -> None:
        """Initialize with empty storage."""
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def add(self, todo: Todo) -> None:
        """Add a new todo.

        Args:
            todo: The todo to add.

        Raises:
            ValueError: If the todo ID doesn't match expected auto-generated ID.
        """
        if todo.id != self._next_id:
            raise ValueError("Todo ID must be auto-generated")
        self._todos.append(todo)
        self._next_id += 1

    def get_all(self) -> List[Todo]:
        """Get all todos.

        Returns:
            A copy of the list of all todos.
        """
        return list(self._todos)

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Get todo by ID.

        Args:
            id: The todo ID.

        Returns:
            The todo if found, None otherwise.
        """
        for todo in self._todos:
            if todo.id == id:
                return todo
        return None

    def update(self, todo: Todo) -> None:
        """Update existing todo.

        Args:
            todo: The todo to update.

        Raises:
            ValueError: If the todo ID is not found.
        """
        for i, existing in enumerate(self._todos):
            if existing.id == todo.id:
                self._todos[i] = todo
                return
        raise ValueError(f"Todo with ID {todo.id} not found")

    def delete(self, id: int) -> None:
        """Delete todo by ID.

        Args:
            id: The todo ID.

        Raises:
            ValueError: If the todo ID is not found.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == id:
                self._todos.pop(i)
                return
        raise ValueError(f"Todo with ID {id} not found")
