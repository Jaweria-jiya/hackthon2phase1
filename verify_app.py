#!/usr/bin/env python3
"""
Final verification script for the Todo Console App.
This script verifies that all components of the application work correctly.
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all modules can be imported without errors."""
    print("Testing module imports...")

    modules_to_test = [
        "todo_app",
        "todo_app.domain.models",
        "todo_app.domain.rules",
        "todo_app.infrastructure.memory_repo",
        "todo_app.application.todo_service",
        "todo_app.ui.console",
        "todo_app.ui.prompts",
        "todo_app.utils.styling"
    ]

    for module in modules_to_test:
        try:
            __import__(module)
            print(f"  + {module} - OK")
        except ImportError as e:
            print(f"  - {module} - ERROR: {e}")
            return False

    return True

def test_basic_functionality():
    """Test basic functionality of the todo app."""
    print("\nTesting basic functionality...")

    try:
        from todo_app.domain.models import Todo
        from todo_app.domain.rules import validate_title, validate_description
        from todo_app.infrastructure.memory_repo import MemoryTodoRepository
        from todo_app.application.todo_service import TodoService

        # Test creating repository and service
        repo = MemoryTodoRepository()
        service = TodoService(repo)
        print("  + Repository and service creation - OK")

        # Test adding a todo
        todo = service.add_todo("Test todo", "Test description")
        print(f"  + Add todo - OK (ID: {todo.id})")

        # Test listing todos
        todos = service.list_todos()
        print(f"  + List todos - OK ({len(todos)} todo(s))")

        # Test updating todo
        updated = service.update_todo(todo.id, new_title="Updated todo")
        print(f"  + Update todo - OK (Title: {updated.title})")

        # Test completing todo
        completed = service.complete_todo(todo.id, True)
        print(f"  + Complete todo - OK (Completed: {completed.completed})")

        # Test deleting todo
        service.delete_todo(todo.id)
        remaining = service.list_todos()
        print(f"  + Delete todo - OK (Remaining: {len(remaining)})")

        return True

    except Exception as e:
        print(f"  - Basic functionality test - ERROR: {e}")
        return False

def check_project_structure():
    """Check that required files and directories exist."""
    print("\nChecking project structure...")

    required_paths = [
        "todo_app/",
        "todo_app/main.py",
        "todo_app/domain/models.py",
        "todo_app/domain/rules.py",
        "todo_app/infrastructure/memory_repo.py",
        "todo_app/application/todo_service.py",
        "todo_app/ui/console.py",
        "todo_app/ui/prompts.py",
        "todo_app/utils/styling.py",
        "requirements.txt",
        "README.md"
    ]

    all_good = True
    for path in required_paths:
        if os.path.exists(path):
            print(f"  + {path} - EXISTS")
        else:
            print(f"  - {path} - MISSING")
            all_good = False

    return all_good

def main():
    """Run all verification tests."""
    print("Todo Console App - Final Verification")
    print("=" * 40)

    all_tests_passed = True

    # Run all tests
    all_tests_passed &= test_imports()
    all_tests_passed &= test_basic_functionality()
    all_tests_passed &= check_project_structure()

    print("\n" + "=" * 40)
    if all_tests_passed:
        print("SUCCESS! ALL TESTS PASSED! The Todo Console App is working correctly.")
        print("\nThe application is ready for use:")
        print("  - Run: python todo_app/main.py")
        print("  - Test: pytest")
    else:
        print("FAILURE! SOME TESTS FAILED! Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()