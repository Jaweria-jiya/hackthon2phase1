"""Domain models for the Todo application."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """Represents a single task/todo item.

    Attributes:
        id: Unique identifier for the todo (auto-generated).
        title: Title/name of the todo (required, non-empty, 1-200 chars).
        description: Detailed description of the todo (optional, max 500 chars).
        completed: Completion status (False by default).
    """

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
