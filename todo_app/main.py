"""Main application entry point for Todo Console App."""

import sys

from todo_app.application.todo_service import TodoService
from todo_app.infrastructure.memory_repo import MemoryTodoRepository
from todo_app.ui.console import (
    render_error,
    render_main_menu,
    render_success,
    render_todo_list,
    render_warning,
)
from todo_app.ui.prompts import (
    ask_for_confirmation,
    ask_for_menu_choice,
    ask_for_new_field,
    ask_for_todo_description,
    ask_for_todo_id,
    ask_for_todo_title,
)


def handle_add_todo(service: TodoService) -> None:
    """Handle Add Todo menu option.

    Args:
        service: The TodoService instance.
    """
    print("\nAdd New Todo")
    print("-" * 20)

    title = ask_for_todo_title()
    description = ask_for_todo_description()

    todo = service.add_todo(title, description)
    print()
    render_success("Todo added successfully!")
    print(f"ID: {todo.id}")
    print(f"Title: {todo.title}")
    if todo.description:
        print(f"Description: {todo.description}")
    print(f"Status: {'Completed' if todo.completed else 'Pending'}")


def handle_list_todos(service: TodoService) -> None:
    """Handle List Todos menu option.

    Args:
        service: The TodoService instance.
    """
    todos = service.list_todos()
    render_todo_list(todos)


def handle_update_todo(service: TodoService) -> None:
    """Handle Update Todo menu option.

    Args:
        service: The TodoService instance.
    """
    print("\nUpdate Todo")
    print("-" * 20)

    todos = service.list_todos()
    if not todos:
        render_error("No todos to update. Add one first!")
        return

    todo_id = ask_for_todo_id(todos, "update")
    if todo_id is None:
        return

    todo = service.get_by_id(todo_id)
    if todo is None:
        render_error(f"Todo with ID {todo_id} not found.")
        return

    new_title = ask_for_new_field("title", todo.title)
    new_description = ask_for_new_field("description", todo.description)

    if new_title is None and new_description is None:
        print("No changes made.")
        return

    service.update_todo(todo_id, new_title, new_description)
    render_success("Todo updated successfully!")


def handle_delete_todo(service: TodoService) -> None:
    """Handle Delete Todo menu option.

    Args:
        service: The TodoService instance.
    """
    print("\nDelete Todo")
    print("-" * 20)

    todos = service.list_todos()
    if not todos:
        render_error("No todos to delete. Add one first!")
        return

    todo_id = ask_for_todo_id(todos, "delete")
    if todo_id is None:
        return

    todo = service.get_by_id(todo_id)
    if todo is None:
        render_error(f"Todo with ID {todo_id} not found.")
        return

    confirmed = ask_for_confirmation(f"Are you sure you want to delete \"{todo.title}\"")
    if not confirmed:
        print("Deletion cancelled.")
        return

    service.delete_todo(todo_id)
    render_success("Todo deleted successfully!")


def handle_complete_todo(service: TodoService) -> None:
    """Handle Complete Todo menu option.

    Args:
        service: The TodoService instance.
    """
    print("\nComplete Todo")
    print("-" * 20)

    todos = service.list_todos()
    if not todos:
        render_error("No todos to complete. Add one first!")
        return

    todo_id = ask_for_todo_id(todos, "mark as complete/incomplete")
    if todo_id is None:
        return

    todo = service.get_by_id(todo_id)
    if todo is None:
        render_error(f"Todo with ID {todo_id} not found.")
        return

    new_status = not todo.completed
    service.complete_todo(todo_id, new_status)

    status_text = "completed" if new_status else "incomplete"
    render_success(f"Todo marked as {status_text}!")


def show_app_header() -> None:
    """Show application header."""
    print()
    print("=" * 50)
    print("  Todo Console App v1.0".center(50))
    print("=" * 50)


def handle_exit() -> None:
    """Handle exit option."""
    print()
    print("Thanks for using Todo Console App!")
    print("👋")


def main() -> None:
    """Main application loop."""
    repository = MemoryTodoRepository()
    service = TodoService(repository)

    show_app_header()

    while True:
        try:
            render_main_menu()
            choice = ask_for_menu_choice(6)

            if choice == 1:
                handle_add_todo(service)
            elif choice == 2:
                handle_list_todos(service)
            elif choice == 3:
                handle_update_todo(service)
            elif choice == 4:
                handle_delete_todo(service)
            elif choice == 5:
                handle_complete_todo(service)
            elif choice == 6:
                handle_exit()
                break

        except KeyboardInterrupt:
            print()
            print("\nInterrupted by user. Exiting...")
            sys.exit(0)
        except Exception as e:
            print()
            render_error(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
