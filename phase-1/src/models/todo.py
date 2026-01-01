from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """
    Represents a Todo item with required attributes.

    According to the specification:
    - id: Unique identifier (auto-generated)
    - title: Required string (non-empty, non-whitespace)
    - description: Optional string (may be empty)
    - completed: Boolean (default: False/incomplete)
    - created_at: Timestamp (auto-generated)
    - updated_at: Timestamp (auto-generated)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def __post_init__(self):
        """Set default timestamps if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = self.created_at

    def validate(self) -> bool:
        """
        Validates the Todo object according to the specification.

        Returns:
            bool: True if valid, False otherwise
        """
        # Title must contain at least one non-whitespace character
        if not self.title or not self.title.strip():
            return False
        # Title must be a string
        if not isinstance(self.title, str):
            return False
        # Description must be a string (empty allowed)
        if not isinstance(self.description, str):
            return False
        # Completed must be a boolean
        if not isinstance(self.completed, bool):
            return False
        return True

    def to_dict(self) -> dict:
        """Convert the Todo to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }