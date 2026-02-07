"""
Enhanced TodoItem model with priority, tags, due dates, and recurrence for the Advanced-Level Python Console Todo App.
"""

from datetime import datetime
from enum import Enum
from typing import Optional, Set
from .recurrence_rule import RecurrenceRule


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
        due_date (datetime): Optional due date/time for the todo item (nullable)
        recurrence_rule (RecurrenceRule): Optional recurrence rule for recurring tasks (nullable)
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None,
                 priority: PriorityEnum = PriorityEnum.MEDIUM, tags: Optional[Set[TagEnum]] = None,
                 is_completed: bool = False, due_date: Optional[datetime] = None, 
                 recurrence_rule: Optional[RecurrenceRule] = None):
        """
        Initializes a new TodoItem instance.

        Args:
            id (int): Unique identifier for the todo item
            title (str): Title of the todo item (1-100 characters)
            description (str, optional): Description of the todo item (max 500 characters)
            priority (PriorityEnum): Priority level of the todo item (default: MEDIUM)
            tags (Set[TagEnum], optional): Set of tags for the todo item (default: empty set)
            is_completed (bool): Whether the todo is completed (default: False)
            due_date (datetime, optional): Due date/time for the todo item (default: None)
            recurrence_rule (RecurrenceRule, optional): Recurrence rule for recurring tasks (default: None)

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
        self.due_date = self._validate_due_date(due_date)
        self.recurrence_rule = recurrence_rule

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
    
    def _validate_due_date(self, due_date: Optional[datetime]) -> Optional[datetime]:
        """Validates the due date according to specification."""
        if due_date is not None:
            if not isinstance(due_date, datetime):
                raise ValueError(f"Due date must be a valid datetime object. Got: {type(due_date)}")
            # Allow due dates that are today or in the future (not just future dates)
            if due_date.date() < datetime.now().date():
                raise ValueError(f"Due date must be today or in the future. Provided: {due_date}")
        return due_date

    def update(self, title: Optional[str] = None, description: Optional[str] = None,
               priority: Optional[PriorityEnum] = None, tags: Optional[Set[TagEnum]] = None,
               is_completed: Optional[bool] = None, due_date: Optional[datetime] = None,
               recurrence_rule: Optional[RecurrenceRule] = None) -> None:
        """
        Updates the properties of the todo item.

        Args:
            title (str, optional): New title for the todo item
            description (str, optional): New description for the todo item
            priority (PriorityEnum, optional): New priority for the todo item
            tags (Set[TagEnum], optional): New tags for the todo item
            is_completed (bool, optional): New completion status for the todo item
            due_date (datetime, optional): New due date for the todo item
            recurrence_rule (RecurrenceRule, optional): New recurrence rule for the todo item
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
        if due_date is not None:
            self.due_date = self._validate_due_date(due_date)
        if recurrence_rule is not None:
            self.recurrence_rule = recurrence_rule

    def to_dict(self) -> dict:
        """Converts the TodoItem to a dictionary representation."""
        result = {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'tags': [tag.value for tag in sorted(self.tags, key=lambda x: x.name)],  # Sort tags by name for consistent output
            'is_completed': self.is_completed,
            'created_at': self.created_at.isoformat()
        }

        if self.due_date:
            result['due_date'] = self.due_date.isoformat()

        if self.recurrence_rule:
            result['recurrence_rule'] = self.recurrence_rule.to_dict()

        return result

    def __repr__(self) -> str:
        """Returns a string representation of the TodoItem."""
        status = "✓" if self.is_completed else "○"
        priority_char = self.priority.name[0]  # H for High, M for Medium, L for Low
        tags_str = ",".join([tag.name[0] for tag in self.tags])  # W for Work, H for Home, P for Personal
        due_info = f" (due: {self.due_date.strftime('%Y-%m-%d')})" if self.due_date else ""
        recur_info = f" [R]" if self.recurrence_rule else ""
        return f"[{status}] #{self.id} [{priority_char}][{tags_str}]{recur_info}{due_info}: {self.title}"