"""Business rules and validation logic for Todo entities."""

from typing import Optional

from todo_app.domain.models import Todo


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


def update_todo(
    todo: Todo,
    new_title: Optional[str] = None,
    new_description: Optional[str] = None
) -> Todo:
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
