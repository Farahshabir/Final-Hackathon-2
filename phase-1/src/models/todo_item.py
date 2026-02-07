"""
Enhanced TodoItem model with priority and tags for the Intermediate-Level Python Console Todo App.
"""

from datetime import datetime
from enum import Enum
from typing import Optional, Set


class PriorityEnum(Enum):
    """
    Enumeration for priority levels.
    """
    HIGH = "High"
    MEDIUM = "Medium"  # Default priority
    LOW = "Low"


class TagEnum(Enum):
    """
    Enumeration for tag categories.
    """
    WORK = "Work"
    HOME = "Home"
    PERSONAL = "Personal"


class TodoItem:
    """
    Represents a single todo item with enhanced properties as defined in the specification.
    
    Attributes:
        id (int): Unique identifier for the todo item (auto-generated)
        title (str): Required title of the todo item (non-empty, max 100 characters)
        description (str): Optional description of the todo item (nullable, max 500 characters)
        priority (PriorityEnum): Priority level of the todo item (High, Medium, Low; default: Medium)
        tags (Set[TagEnum]): Set of tags/categories for the todo item (Work, Home, Personal; default: empty set)
        is_completed (bool): Flag indicating whether the todo is completed (default: False)
        created_at (datetime): Timestamp when the todo was created (auto-generated)
    """
    
    def __init__(self, id: int, title: str, description: Optional[str] = None, 
                 priority: PriorityEnum = PriorityEnum.MEDIUM, tags: Optional[Set[TagEnum]] = None,
                 is_completed: bool = False):
        """
        Initializes a new TodoItem instance.
        
        Args:
            id (int): Unique identifier for the todo item
            title (str): Title of the todo item (1-100 characters)
            description (str, optional): Description of the todo item (max 500 characters)
            priority (PriorityEnum): Priority level of the todo item (default: MEDIUM)
            tags (Set[TagEnum], optional): Set of tags for the todo item (default: empty set)
            is_completed (bool): Whether the todo is completed (default: False)
        
        Raises:
            ValueError: If title is empty, exceeds length, or priority/tags are invalid
        """
        self.id = id
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.priority = self._validate_priority(priority)
        self.tags = self._validate_tags(tags or set())
        self.is_completed = is_completed
        self.created_at = datetime.now()
    
    def _validate_title(self, title: str) -> str:
        """Validates the title according to specification."""
        if not title or len(title.strip()) == 0:
            raise ValueError("Title is required and cannot be empty")
        if len(title) > 100:
            raise ValueError(f"Title exceeds 100 characters. Current length: {len(title)}")
        return title.strip()
    
    def _validate_description(self, description: Optional[str]) -> Optional[str]:
        """Validates the description according to specification."""
        if description is None:
            return None
        if len(description) > 500:
            raise ValueError(f"Description exceeds 500 characters. Current length: {len(description)}")
        return description
    
    def _validate_priority(self, priority: PriorityEnum) -> PriorityEnum:
        """Validates the priority according to specification."""
        if not isinstance(priority, PriorityEnum):
            raise ValueError(f"Priority must be a valid PriorityEnum value. Got: {priority}")
        return priority
    
    def _validate_tags(self, tags: Set[TagEnum]) -> Set[TagEnum]:
        """Validates the tags according to specification."""
        for tag in tags:
            if not isinstance(tag, TagEnum):
                raise ValueError(f"All tags must be valid TagEnum values. Invalid tag: {tag}")
        return tags
    
    def update(self, title: Optional[str] = None, description: Optional[str] = None, 
               priority: Optional[PriorityEnum] = None, tags: Optional[Set[TagEnum]] = None,
               is_completed: Optional[bool] = None) -> None:
        """
        Updates the properties of the todo item.
        
        Args:
            title (str, optional): New title for the todo item
            description (str, optional): New description for the todo item
            priority (PriorityEnum, optional): New priority for the todo item
            tags (Set[TagEnum], optional): New tags for the todo item
            is_completed (bool, optional): New completion status for the todo item
        """
        if title is not None:
            self.title = self._validate_title(title)
        if description is not None:
            self.description = self._validate_description(description)
        if priority is not None:
            self.priority = self._validate_priority(priority)
        if tags is not None:
            self.tags = self._validate_tags(tags)
        if is_completed is not None:
            self.is_completed = is_completed
    
    def to_dict(self) -> dict:
        """Converts the TodoItem to a dictionary representation."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'tags': [tag.value for tag in self.tags],
            'is_completed': self.is_completed,
            'created_at': self.created_at.isoformat()
        }
    
    def __repr__(self) -> str:
        """Returns a string representation of the TodoItem."""
        status = "✓" if self.is_completed else "○"
        priority_char = self.priority.name[0]  # H for High, M for Medium, L for Low
        tags_str = ",".join([tag.name[0] for tag in self.tags])  # W for Work, H for Home, P for Personal
        return f"[{status}] #{self.id} [{priority_char}][{tags_str}]: {self.title}"