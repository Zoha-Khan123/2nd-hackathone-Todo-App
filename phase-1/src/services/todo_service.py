from datetime import datetime
from typing import Dict, List, Optional
from src.models.todo import Todo


class TodoService:
    """
    Service class for managing Todo items in memory.

    According to the specification:
    - Stores all data in memory only (no persistence)
    - Generates unique IDs automatically
    - Sets default values for new todos
    - Provides methods to add, update, delete, and retrieve todos
    """

    def __init__(self):
        """Initialize the service with an empty storage and ID counter."""
        self._todos: Dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """
        Creates a new Todo with the provided parameters.

        Args:
            title: Required string (non-empty after whitespace removal)
            description: Optional string (default: empty string)

        Returns:
            New Todo instance with generated ID and timestamps

        Raises:
            ValueError: If title is invalid
        """
        # Validate the title
        if not self.validate_title(title):
            raise ValueError("Title cannot be empty or whitespace-only")

        # Create a new Todo with auto-generated ID and default values
        todo_id = self._get_next_id()
        new_todo = Todo(
            id=todo_id,
            title=title,
            description=description,
            completed=False,  # Default to incomplete
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        # Store the new todo
        self._todos[todo_id] = new_todo

        return new_todo

    def validate_title(self, title: str) -> bool:
        """
        Validates that title meets requirements.

        Args:
            title: String to validate

        Returns:
            True if valid, False otherwise
        """
        # Check that title is not empty or whitespace-only
        if not title or not title.strip():
            return False
        # Ensure it's a string
        if not isinstance(title, str):
            return False
        # Check length constraints
        if len(title.strip()) > 255:
            return False
        return True

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a Todo by ID.

        Args:
            todo_id: The ID of the Todo to retrieve

        Returns:
            The Todo if found, None otherwise
        """
        return self._todos.get(todo_id)

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all Todos.

        Returns:
            List of all Todos
        """
        return list(self._todos.values())

    def _get_next_id(self) -> int:
        """
        Generate the next unique ID.

        Returns:
            The next available ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def update_todo(self, todo_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, completed: Optional[bool] = None) -> Optional[Todo]:
        """
        Update a Todo with the provided parameters.

        Args:
            todo_id: The ID of the Todo to update
            title: New title (optional)
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            Updated Todo if found, None if not found
        """
        if todo_id not in self._todos:
            return None

        todo = self._todos[todo_id]

        # Update fields if provided
        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        if completed is not None:
            todo.completed = completed

        # Update the timestamp
        todo.updated_at = datetime.now()

        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a Todo by ID.

        Args:
            todo_id: The ID of the Todo to delete

        Returns:
            True if deleted, False if not found
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False