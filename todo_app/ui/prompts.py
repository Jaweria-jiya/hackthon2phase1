"""User input prompts and validation helpers."""

from typing import List, Optional

from todo_app.domain.models import Todo


def ask_for_menu_choice(max_choice: int) -> int:
    """Ask user for menu choice with validation.

    Args:
        max_choice: Maximum valid choice number.

    Returns:
        The validated menu choice as integer.
    """
    while True:
        try:
            choice = input(f"\nEnter your choice (1-{max_choice}): ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= max_choice:
                return choice_num
            print(f"Invalid choice. Please enter a number between 1 and {max_choice}.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def ask_for_todo_title() -> str:
    """Ask user for todo title with validation.

    Returns:
        The validated todo title.
    """
    while True:
        title = input("Enter todo title: ").strip()
        if not title:
            print("Title cannot be empty. Please try again.")
        elif len(title) > 200:
            print("Title too long (max 200 characters). Please try again.")
        else:
            return title


def ask_for_todo_description() -> Optional[str]:
    """Ask user for optional todo description with validation.

    Returns:
        The description if provided, None otherwise.
    """
    description = input("Enter todo description (optional, press Enter to skip): ").strip()
    if not description:
        return None

    while len(description) > 500:
        print("Description too long (max 500 characters). Please try again.")
        description = input("Enter todo description (optional, press Enter to skip): ").strip()
        if not description:
            return None

    return description


def ask_for_todo_id(todos: List[Todo], action: str = "update") -> Optional[int]:
    """Ask user for todo ID with validation.

    Args:
        todos: List of available todos.
        action: The action being performed (for error messages).

    Returns:
        The validated todo ID, or None if list is empty.
    """
    if not todos:
        return None

    available_ids = [str(todo.id) for todo in todos]
    ids_str = ", ".join(available_ids)

    while True:
        try:
            id_input = input(f"\nEnter todo ID to {action} (available: {ids_str}): ").strip()
            if not id_input:
                print("ID cannot be empty.")
                continue

            todo_id = int(id_input)
            if any(todo.id == todo_id for todo in todos):
                return todo_id
            print(f"Todo with ID {todo_id} not found. Available IDs: {ids_str}")
        except ValueError:
            print("Invalid input. Please enter a number.")


def ask_for_new_field(field_name: str, current_value: Optional[str] = None) -> Optional[str]:
    """Ask user for new field value with option to keep current.

    Args:
        field_name: Name of the field (for prompt).
        current_value: Current value (for display).

    Returns:
        New value if provided, None to keep current.
    """
    current = current_value if current_value else "None"
    prompt = f"Enter new {field_name} (press Enter to keep '{current}'): "
    new_value = input(prompt).strip()

    if not new_value:
        return None

    return new_value


def ask_for_confirmation(prompt: str) -> bool:
    """Ask user for yes/no confirmation.

    Args:
        prompt: The confirmation prompt.

    Returns:
        True if user confirms, False otherwise.
    """
    while True:
        response = input(f"{prompt} (y/n): ").strip().lower()
        if response in ('y', 'yes'):
            return True
        if response in ('n', 'no'):
            return False
        print("Please enter 'y' or 'n'.")
