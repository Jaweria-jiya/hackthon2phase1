"""Application service layer for coordinating todo operations."""

from typing import List, Optional

from todo_app.domain.models import Todo
from todo_app.domain.rules import mark_completed, update_todo, validate_description, validate_title
from todo_app.infrastructure.memory_repo import TodoRepository, MemoryTodoRepository


class TodoService:
    """Service layer for Todo operations.

    This service coordinates between the repository and domain rules,
    providing a clean API for the UI layer and future AI integration.
    """

    def __init__(self, repository: TodoRepository) -> None:
        """Initialize service with repository.

        Args:
            repository: The repository for todo storage.
        """
        self.repository = repository

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """Add a new todo to the repository.

        Args:
            title: The todo title (required, non-empty, 1-200 chars).
            description: Optional todo description (max 500 chars).

        Returns:
            The created Todo object.

        Raises:
            ValueError: If title or description is invalid.
        """
        validate_title(title)
        if description is not None:
            validate_description(description)

        # Get next ID from repository
        if isinstance(self.repository, MemoryTodoRepository):
            todo = Todo(
                id=self.repository._next_id,
                title=title,
                description=description,
                completed=False
            )
        else:
            # For other repository types, we'd need a different approach
            raise NotImplementedError("Only MemoryTodoRepository is supported in Phase I")

        self.repository.add(todo)
        return todo

    def list_todos(self) -> List[Todo]:
        """Get all todos from the repository.

        Returns:
            List of all todos.
        """
        return self.repository.get_all()

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Get a todo by its ID.

        Args:
            id: The todo ID.

        Returns:
            The todo if found, None otherwise.
        """
        return self.repository.get_by_id(id)

    def update_todo(
        self,
        id: int,
        new_title: Optional[str] = None,
        new_description: Optional[str] = None
    ) -> Todo:
        """Update an existing todo.

        Args:
            id: The todo ID.
            new_title: New title (None to keep current).
            new_description: New description (None to keep current).

        Returns:
            The updated Todo object.

        Raises:
            ValueError: If ID not found or new values are invalid.
        """
        todo = self.repository.get_by_id(id)
        if todo is None:
            raise ValueError(f"Todo with ID {id} not found")

        update_todo(todo, new_title, new_description)
        self.repository.update(todo)
        return todo

    def delete_todo(self, id: int) -> None:
        """Delete a todo.

        Args:
            id: The todo ID.

        Raises:
            ValueError: If ID not found.
        """
        self.repository.delete(id)

    def complete_todo(self, id: int, completed: bool = True) -> Todo:
        """Mark todo as completed or incomplete.

        Args:
            id: The todo ID.
            completed: True to mark complete, False to mark incomplete.

        Returns:
            The updated Todo object.

        Raises:
            ValueError: If ID not found.
        """
        todo = self.repository.get_by_id(id)
        if todo is None:
            raise ValueError(f"Todo with ID {id} not found")

        mark_completed(todo, completed)
        self.repository.update(todo)
        return todo
