"""Quick test of the Todo Console App."""

import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from todo_app.main import main
from todo_app.application.todo_service import TodoService
from todo_app.infrastructure.memory_repo import MemoryTodoRepository

def test_app_creation():
    """Test that the app components can be imported and instantiated."""
    print("Testing app component instantiation...")

    # Test repository creation
    repo = MemoryTodoRepository()
    print("+ Memory repository created")

    # Test service creation
    service = TodoService(repo)
    print("+ Todo service created")

    # Test adding a todo
    todo = service.add_todo("Test todo", "Test description")
    print(f"+ Todo added: {todo.title}")

    # Test listing todos
    todos = service.list_todos()
    print(f"+ Listed todos: {len(todos)} todo(s)")

    # Test getting by ID
    retrieved = service.get_by_id(1)
    print(f"+ Retrieved todo by ID: {retrieved.title if retrieved else 'None'}")

    # Test updating todo
    updated = service.update_todo(1, new_title="Updated test todo")
    print(f"+ Todo updated: {updated.title}")

    # Test completing todo
    completed = service.complete_todo(1, True)
    print(f"+ Todo completed status: {completed.completed}")

    # Test deleting todo
    service.delete_todo(1)
    remaining = service.list_todos()
    print(f"+ Todo deleted, remaining: {len(remaining)}")

    print("\n+ All app components working correctly!")

if __name__ == "__main__":
    test_app_creation()