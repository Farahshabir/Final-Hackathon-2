"""
Business logic for todo operations with search, filter, and sort capabilities in the Todo application.
"""

from typing import List, Optional, Set
from src.models.todo_item import TodoItem, PriorityEnum, TagEnum
from src.lib.errors import TodoNotFoundError, ValidationError


class TodoService:
    """
    Service class that manages the collection of TodoItem objects and provides
    methods for adding, removing, updating, and retrieving items, as well as
    search, filter, and sort operations.
    """
    
    def __init__(self):
        """Initializes the TodoService with an empty list of todos."""
        self.todos: List[TodoItem] = []
        self.next_id = 1
    
    def add_item(self, title: str, description: Optional[str] = None, 
                 priority: PriorityEnum = PriorityEnum.MEDIUM, 
                 tags: Optional[Set[TagEnum]] = None) -> TodoItem:
        """
        Creates and adds a new TodoItem with priority and tags.
        
        Args:
            title (str): Title of the todo item (required)
            description (str, optional): Description of the todo item
            priority (PriorityEnum): Priority level of the todo item (default: MEDIUM)
            tags (Set[TagEnum], optional): Set of tags for the todo item (default: empty set)
            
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
            tags=tags or set()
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
                    is_completed: Optional[bool] = None) -> TodoItem:
        """
        Updates properties of a TodoItem.
        
        Args:
            id (int): The ID of the TodoItem to update
            title (str, optional): New title for the TodoItem
            description (str, optional): New description for the TodoItem
            priority (PriorityEnum, optional): New priority for the TodoItem
            tags (Set[TagEnum], optional): New tags for the TodoItem
            is_completed (bool, optional): New completion status for the TodoItem
            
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
            is_completed=is_completed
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