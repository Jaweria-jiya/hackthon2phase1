"""Basic tests for the Todo Console App."""

import pytest
from todo_app.domain.models import Todo
from todo_app.domain.rules import validate_title, validate_description, update_todo, mark_completed
from todo_app.infrastructure.memory_repo import MemoryTodoRepository
from todo_app.application.todo_service import TodoService


def test_create_todo():
    """Test creating a todo with valid data."""
    repo = MemoryTodoRepository()
    service = TodoService(repo)

    todo = service.add_todo("Test todo", "Test description")

    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.description == "Test description"
    assert todo.completed is False


def test_validate_title():
    """Test title validation."""
    # Valid title
    validate_title("Valid title")

    # Empty title
    with pytest.raises(ValueError, match="Title cannot be empty"):
        validate_title("")

    # Whitespace-only title
    with pytest.raises(ValueError, match="Title cannot be empty"):
        validate_title("   ")

    # Too long title
    with pytest.raises(ValueError, match="Title too long"):
        validate_title("x" * 201)


def test_validate_description():
    """Test description validation."""
    # Valid description
    validate_description("Valid description")

    # None description (valid)
    validate_description(None)

    # Too long description
    with pytest.raises(ValueError, match="Description too long"):
        validate_description("x" * 501)


def test_update_todo():
    """Test updating a todo."""
    todo = Todo(id=1, title="Original", description="Original desc")

    updated = update_todo(todo, new_title="Updated", new_description="Updated desc")

    assert updated.title == "Updated"
    assert updated.description == "Updated desc"


def test_mark_completed():
    """Test marking todo as completed."""
    todo = Todo(id=1, title="Test", completed=False)

    completed_todo = mark_completed(todo, True)

    assert completed_todo.completed is True

    incomplete_todo = mark_completed(todo, False)

    assert incomplete_todo.completed is False


def test_repository_operations():
    """Test repository operations."""
    repo = MemoryTodoRepository()

    # Add a todo
    todo = Todo(id=1, title="Test", completed=False)
    repo.add(todo)

    # Get all todos
    todos = repo.get_all()
    assert len(todos) == 1
    assert todos[0].id == 1

    # Get by ID
    retrieved = repo.get_by_id(1)
    assert retrieved is not None
    assert retrieved.title == "Test"

    # Update todo
    updated_todo = Todo(id=1, title="Updated", completed=True)
    repo.update(updated_todo)

    retrieved_after_update = repo.get_by_id(1)
    assert retrieved_after_update.title == "Updated"
    assert retrieved_after_update.completed is True

    # Delete todo
    repo.delete(1)
    deleted = repo.get_by_id(1)
    assert deleted is None


def test_service_operations():
    """Test service operations."""
    repo = MemoryTodoRepository()
    service = TodoService(repo)

    # Add todo
    todo = service.add_todo("Service test", "Service description")
    assert todo.id == 1
    assert todo.title == "Service test"

    # List todos
    todos = service.list_todos()
    assert len(todos) == 1

    # Update todo
    updated = service.update_todo(1, new_title="Updated service test")
    assert updated.title == "Updated service test"

    # Complete todo
    completed = service.complete_todo(1, True)
    assert completed.completed is True

    # Delete todo
    service.delete_todo(1)
    remaining = service.list_todos()
    assert len(remaining) == 0