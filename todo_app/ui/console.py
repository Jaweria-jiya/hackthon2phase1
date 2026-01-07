"""Console rendering and output formatting."""

from todo_app.utils.styling import (
    ARROW,
    CHECK_MARK,
    CROSS_MARK,
    ERROR,
    INFO,
    RESET,
    SUCCESS,
    WARNING,
    WARNING_ICON,
    divider,
    header,
)


def render_success(message: str) -> None:
    """Render a success message in green.

    Args:
        message: The message to display.
    """
    print(f"{SUCCESS}{CHECK_MARK} {message}{RESET}")


def render_error(message: str) -> None:
    """Render an error message in red.

    Args:
        message: The message to display.
    """
    print(f"{ERROR}{CROSS_MARK} Error: {message}{RESET}")


def render_warning(message: str) -> None:
    """Render a warning message in yellow.

    Args:
        message: The message to display.
    """
    print(f"{WARNING}{WARNING_ICON} {message}{RESET}")


def render_info(message: str) -> None:
    """Render an info message in blue.

    Args:
        message: The message to display.
    """
    print(f"{INFO}{ARROW} {message}{RESET}")


def render_main_menu() -> None:
    """Render the main menu options."""
    print()
    print("Main Menu:")
    print("1. Add Todo")
    print("2. List Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Complete Todo")
    print("6. Exit")


def render_todo_list(todos: list) -> None:
    """Render the list of todos.

    Args:
        todos: List of Todo objects to display.
    """
    print()
    print(header("Your Todos", 50))
    print()

    if not todos:
        print("  No todos yet. Add one to get started!")
        print()
        return

    for todo in todos:
        status = f"[{CHECK_MARK}]" if todo.completed else "[ ]"
        print(f"{todo.id}. {status} {todo.title}")
        if todo.description:
            print(f"   Description: {todo.description}")
        print()

    pending = sum(1 for t in todos if not t.completed)
    completed = sum(1 for t in todos if t.completed)
    print(divider("=", 50))
    print(f"Total: {pending} pending, {completed} completed")
