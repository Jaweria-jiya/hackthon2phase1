"""Styling utilities for colored console output."""

# ANSI color codes
SUCCESS = "\033[92m"
ERROR = "\033[91m"
WARNING = "\033[93m"
INFO = "\033[94m"
RESET = "\033[0m"

# ASCII symbols
CHECK_MARK = "[OK]"
CROSS_MARK = "[ERR]"
WARNING_ICON = "[WARN]"
ARROW = "->"


def header(text: str, width: int = 50) -> str:
    """Create a formatted header with borders.

    Args:
        text: The header text.
        width: The width of the header.

    Returns:
        Formatted header string.
    """
    border = "=" * width
    centered = text.center(width)
    return f"{border}\n{centered}\n{border}"


def divider(char: str = "=", width: int = 50) -> str:
    """Create a divider line.

    Args:
        char: The character to use for the divider.
        width: The width of the divider.

    Returns:
        Divider string.
    """
    return char * width
