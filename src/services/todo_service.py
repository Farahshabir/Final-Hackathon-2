"""
Business logic for todo operations with search, filter, sort, recurrence, and due date capabilities in the Todo application.
"""

from datetime import datetime
from typing import List, Optional, Set
from src.models.todo_item import TodoItem, PriorityEnum, TagEnum
from src.models.recurrence_rule import RecurrenceRule
from src.lib.errors import TodoNotFoundError, ValidationError
from .recurrence_engine import RecurrenceEngine


class TodoService:
    """
    Service class that manages the collection of TodoItem objects and provides
    methods for adding, removing, updating, and retrieving items, as well as
    search, filter, sort, recurrence, and due date operations.
    """

    def __init__(self):
        """Initializes the TodoService with an empty list of todos."""
        self.todos: List[TodoItem] = []
        self.next_id = 1
        self.recurrence_engine = RecurrenceEngine()

    def add_item(self, title: str, description: Optional[str] = None,
                 priority: PriorityEnum = PriorityEnum.MEDIUM,
                 tags: Optional[Set[TagEnum]] = None,
                 due_date: Optional[datetime] = None,
                 recurrence_rule: Optional[RecurrenceRule] = None) -> TodoItem:
        """
        Creates and adds a new TodoItem with priority, tags, due date, and recurrence rule.

        Args:
            title (str): Title of the todo item (required)
            description (str, optional): Description of the todo item
            priority (PriorityEnum): Priority level of the todo item (default: MEDIUM)
            tags (Set[TagEnum], optional): Set of tags for the todo item (default: empty set)
            due_date (datetime, optional): Due date/time for the todo item (default: None)
            recurrence_rule (RecurrenceRule, optional): Recurrence rule for recurring tasks (default: None)

        Returns:
            TodoItem: The newly created TodoItem

        Raises:
            ValidationError: If the title is invalid
        """
        new_item = TodoItem(
            id=self.next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags or set(),
            due_date=due_date,
            recurrence_rule=recurrence_rule
        )
        self.todos.append(new_item)
        self.next_id += 1
        return new_item

    def get_all_items(self) -> List[TodoItem]:
        """
        Returns all TodoItems in the collection.

        Returns:
            List[TodoItem]: List of all TodoItems
        """
        return self.todos.copy()

    def get_item_by_id(self, id: int) -> TodoItem:
        """
        Returns a specific TodoItem by ID.

        Args:
            id (int): The ID of the TodoItem to retrieve

        Returns:
            TodoItem: The TodoItem with the specified ID

        Raises:
            TodoNotFoundError: If no TodoItem with the given ID exists
        """
        for todo in self.todos:
            if todo.id == id:
                return todo
        raise TodoNotFoundError(id)

    def update_item(self, id: int, title: Optional[str] = None,
                    description: Optional[str] = None,
                    priority: Optional[PriorityEnum] = None,
                    tags: Optional[Set[TagEnum]] = None,
                    is_completed: Optional[bool] = None,
                    due_date: Optional[datetime] = None,
                    recurrence_rule: Optional[RecurrenceRule] = None) -> TodoItem:
        """
        Updates properties of a TodoItem.

        Args:
            id (int): The ID of the TodoItem to update
            title (str, optional): New title for the TodoItem
            description (str, optional): New description for the TodoItem
            priority (PriorityEnum, optional): New priority for the TodoItem
            tags (Set[TagEnum], optional): New tags for the TodoItem
            is_completed (bool, optional): New completion status for the TodoItem
            due_date (datetime, optional): New due date for the TodoItem
            recurrence_rule (RecurrenceRule, optional): New recurrence rule for the TodoItem

        Returns:
            TodoItem: The updated TodoItem

        Raises:
            TodoNotFoundError: If no TodoItem with the given ID exists
        """
        todo = self.get_item_by_id(id)
        todo.update(
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            is_completed=is_completed,
            due_date=due_date,
            recurrence_rule=recurrence_rule
        )
        return todo

    def delete_item(self, id: int) -> bool:
        """
        Removes a TodoItem from the collection.

        Args:
            id (int): The ID of the TodoItem to delete

        Returns:
            bool: True if the item was deleted

        Raises:
            TodoNotFoundError: If no TodoItem with the given ID exists
        """
        todo = self.get_item_by_id(id)
        self.todos.remove(todo)
        return True

    def get_completed_items(self) -> List[TodoItem]:
        """
        Returns only completed TodoItems.

        Returns:
            List[TodoItem]: List of completed TodoItems
        """
        return [todo for todo in self.todos if todo.is_completed]

    def get_pending_items(self) -> List[TodoItem]:
        """
        Returns only pending TodoItems.

        Returns:
            List[TodoItem]: List of pending TodoItems
        """
        return [todo for todo in self.todos if not todo.is_completed]

    def get_items_by_status(self, status: str) -> List[TodoItem]:
        """
        Returns TodoItems by status (completed, pending, overdue).

        Args:
            status (str): The status to filter by ('completed', 'pending', 'overdue')

        Returns:
            List[TodoItem]: List of TodoItems with the specified status
        """
        status_lower = status.lower()
        
        if status_lower == 'completed':
            return self.get_completed_items()
        elif status_lower == 'pending':
            return self.get_pending_items()
        elif status_lower == 'overdue':
            current_time = datetime.now()
            return [todo for todo in self.todos if todo.due_date and todo.due_date < current_time and not todo.is_completed]
        else:
            raise ValueError(f"Invalid status: {status}. Valid values are 'completed', 'pending', 'overdue'")

    def search_items(self, keyword: str) -> List[TodoItem]:
        """
        Returns TodoItems containing the keyword in title or description.

        Args:
            keyword (str): The keyword to search for (case-insensitive)

        Returns:
            List[TodoItem]: List of TodoItems containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_items = []

        for todo in self.todos:
            # Check if keyword is in title or description (case-insensitive)
            if keyword_lower in todo.title.lower():
                matching_items.append(todo)
            elif todo.description and keyword_lower in todo.description.lower():
                matching_items.append(todo)

        return matching_items

    def filter_by_priority(self, priority: PriorityEnum) -> List[TodoItem]:
        """
        Returns TodoItems with the specified priority.

        Args:
            priority (PriorityEnum): The priority level to filter by

        Returns:
            List[TodoItem]: List of TodoItems with the specified priority
        """
        return [todo for todo in self.todos if todo.priority == priority]

    def filter_by_status(self, is_completed: bool) -> List[TodoItem]:
        """
        Returns TodoItems with the specified completion status.

        Args:
            is_completed (bool): The completion status to filter by

        Returns:
            List[TodoItem]: List of TodoItems with the specified completion status
        """
        return [todo for todo in self.todos if todo.is_completed == is_completed]

    def filter_by_tags(self, tags: Set[TagEnum]) -> List[TodoItem]:
        """
        Returns TodoItems that have any of the specified tags.

        Args:
            tags (Set[TagEnum]): The set of tags to filter by

        Returns:
            List[TodoItem]: List of TodoItems that have any of the specified tags
        """
        matching_items = []

        for todo in self.todos:
            # Check if any of the specified tags are in the todo's tags
            if any(tag in todo.tags for tag in tags):
                matching_items.append(todo)

        return matching_items

    def sort_by_priority(self) -> List[TodoItem]:
        """
        Returns TodoItems sorted by priority (High to Low).

        Returns:
            List[TodoItem]: List of TodoItems sorted by priority
        """
        # Define priority order: High > Medium > Low
        priority_order = {PriorityEnum.HIGH: 1, PriorityEnum.MEDIUM: 2, PriorityEnum.LOW: 3}

        # Sort by priority order (ascending order of priority_order values)
        return sorted(self.todos, key=lambda todo: priority_order[todo.priority])

    def sort_by_date(self) -> List[TodoItem]:
        """
        Returns TodoItems sorted by creation date (oldest to newest).

        Returns:
            List[TodoItem]: List of TodoItems sorted by creation date
        """
        return sorted(self.todos, key=lambda todo: todo.created_at)

    def sort_alphabetically(self) -> List[TodoItem]:
        """
        Returns TodoItems sorted alphabetically by title.

        Returns:
            List[TodoItem]: List of TodoItems sorted alphabetically by title
        """
        return sorted(self.todos, key=lambda todo: todo.title.lower())

    def mark_completed(self, id: int) -> TodoItem:
        """
        Marks a TodoItem as completed and handles recurrence if applicable.

        Args:
            id (int): The ID of the TodoItem to mark as completed

        Returns:
            TodoItem: The completed TodoItem

        Raises:
            TodoNotFoundError: If no TodoItem with the given ID exists
        """
        todo = self.get_item_by_id(id)
        todo.is_completed = True
        
        # If the todo has a recurrence rule, create a new occurrence
        if todo.recurrence_rule and self.recurrence_engine.should_generate_next_occurrence(todo):
            next_todo = self.recurrence_engine.generate_next_occurrence(todo)
            # Set the correct ID for the new occurrence
            next_todo.id = self.next_id
            self.todos.append(next_todo)
            self.next_id += 1
        
        return todo

    def get_items_by_status(self, status: str) -> List[TodoItem]:
        """
        Returns TodoItems by status (completed, pending, overdue).

        Args:
            status (str): The status to filter by ('completed', 'pending', 'overdue')

        Returns:
            List[TodoItem]: List of TodoItems with the specified status
        """
        status_lower = status.lower()
        
        if status_lower == 'completed':
            return self.get_completed_items()
        elif status_lower == 'pending':
            return self.get_pending_items()
        elif status_lower == 'overdue':
            current_time = datetime.now()
            return [todo for todo in self.todos if todo.due_date and todo.due_date < current_time and not todo.is_completed]
        else:
            raise ValueError(f"Invalid status: {status}. Valid values are 'completed', 'pending', 'overdue'")