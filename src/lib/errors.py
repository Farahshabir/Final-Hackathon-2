"""
Error handling and logging infrastructure for the Todo application.
"""


class TodoError(Exception):
    """Base exception class for todo-related errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when a requested todo item is not found."""
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class ValidationError(TodoError):
    """Raised when validation fails."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class TodoServiceError(TodoError):
    """Raised when a service operation fails."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)