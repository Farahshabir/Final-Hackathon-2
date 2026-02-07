"""
Input validation utilities for the Todo application with priority, tag, recurrence, and date validation.
"""

from datetime import datetime
from enum import Enum
from typing import Set
from src.models.todo_item import PriorityEnum, TagEnum


def validate_todo_title(title: str) -> tuple[bool, str]:
    """
    Validates a todo title according to the specification.
    
    Args:
        title (str): The title to validate
        
    Returns:
        tuple[bool, str]: A tuple containing (is_valid, error_message)
    """
    if not title or len(title.strip()) == 0:
        return False, "Title is required and cannot be empty"
    
    if len(title) > 100:
        return False, f"Title exceeds 100 characters. Current length: {len(title)}"
    
    return True, ""


def validate_todo_description(description: str) -> tuple[bool, str]:
    """
    Validates a todo description according to the specification.
    
    Args:
        description (str): The description to validate
        
    Returns:
        tuple[bool, str]: A tuple containing (is_valid, error_message)
    """
    if description and len(description) > 500:
        return False, f"Description exceeds 500 characters. Current length: {len(description)}"
    
    return True, ""


def validate_todo_priority(priority: str) -> tuple[bool, PriorityEnum, str]:
    """
    Validates a todo priority input.
    
    Args:
        priority (str): The priority string to validate (H, M, L or full names)
        
    Returns:
        tuple[bool, PriorityEnum, str]: A tuple containing (is_valid, parsed_priority, error_message)
    """
    priority_upper = priority.upper().strip()
    
    # Handle single character inputs
    if priority_upper == 'H':
        return True, PriorityEnum.HIGH, ""
    elif priority_upper == 'M':
        return True, PriorityEnum.MEDIUM, ""
    elif priority_upper == 'L':
        return True, PriorityEnum.LOW, ""
    
    # Handle full name inputs
    for priority_enum in PriorityEnum:
        if priority_upper == priority_enum.name.upper() or priority_upper == priority_enum.value.upper():
            return True, priority_enum, ""
    
    return False, PriorityEnum.MEDIUM, f"Invalid priority value: {priority}. Valid values are H/High, M/Medium, L/Low"


def validate_todo_tags(tags_input: str) -> tuple[bool, Set[TagEnum], str]:
    """
    Validates todo tags input.
    
    Args:
        tags_input (str): The tags string to validate (comma-separated, single chars, etc.)
        
    Returns:
        tuple[bool, Set[TagEnum], str]: A tuple containing (is_valid, parsed_tags, error_message)
    """
    if not tags_input or len(tags_input.strip()) == 0:
        return True, set(), ""
    
    tags_list = [tag.strip().upper() for tag in tags_input.split(',')]
    valid_tags = set()
    
    for tag in tags_list:
        # Handle single character inputs
        if tag == 'W':
            valid_tags.add(TagEnum.WORK)
        elif tag == 'H':
            valid_tags.add(TagEnum.HOME)
        elif tag == 'P':
            valid_tags.add(TagEnum.PERSONAL)
        else:
            # Handle full name inputs
            found = False
            for tag_enum in TagEnum:
                if tag == tag_enum.name.upper() or tag == tag_enum.value.upper():
                    valid_tags.add(tag_enum)
                    found = True
                    break
            if not found:
                return False, set(), f"Invalid tag value: {tag}. Valid values are W/Work, H/Home, P/Personal"
    
    return True, valid_tags, ""


def validate_todo_id(todo_id: str) -> tuple[bool, int, str]:
    """
    Validates a todo ID input.
    
    Args:
        todo_id (str): The ID string to validate
        
    Returns:
        tuple[bool, int, str]: A tuple containing (is_valid, parsed_id, error_message)
    """
    try:
        parsed_id = int(todo_id)
        if parsed_id <= 0:
            return False, 0, "Todo ID must be a positive integer"
        return True, parsed_id, ""
    except ValueError:
        return False, 0, "Invalid ID format. Please enter a valid number"


def validate_non_empty_input(input_str: str, field_name: str) -> tuple[bool, str]:
    """
    Validates that an input string is not empty.
    
    Args:
        input_str (str): The input string to validate
        field_name (str): The name of the field being validated
        
    Returns:
        tuple[bool, str]: A tuple containing (is_valid, error_message)
    """
    if not input_str or len(input_str.strip()) == 0:
        return False, f"{field_name} cannot be empty"
    
    return True, ""


def validate_todo_priority(priority: str) -> tuple[bool, PriorityEnum, str]:
    """
    Validates a todo priority input.
    
    Args:
        priority (str): The priority string to validate (H, M, L or full names)
        
    Returns:
        tuple[bool, PriorityEnum, str]: A tuple containing (is_valid, parsed_priority, error_message)
    """
    priority_upper = priority.upper().strip()
    
    # Handle single character inputs
    if priority_upper == 'H':
        return True, PriorityEnum.HIGH, ""
    elif priority_upper == 'M':
        return True, PriorityEnum.MEDIUM, ""
    elif priority_upper == 'L':
        return True, PriorityEnum.LOW, ""
    
    # Handle full name inputs
    for priority_enum in PriorityEnum:
        if priority_upper == priority_enum.name.upper() or priority_upper == priority_enum.value.upper():
            return True, priority_enum, ""
    
    return False, PriorityEnum.MEDIUM, f"Invalid priority value: {priority}. Valid values are H/High, M/Medium, L/Low"


def validate_todo_tags(tags_input: str) -> tuple[bool, Set[TagEnum], str]:
    """
    Validates todo tags input.
    
    Args:
        tags_input (str): The tags string to validate (comma-separated, single chars, etc.)
        
    Returns:
        tuple[bool, Set[TagEnum], str]: A tuple containing (is_valid, parsed_tags, error_message)
    """
    if not tags_input or len(tags_input.strip()) == 0:
        return True, set(), ""
    
    tags_list = [tag.strip().upper() for tag in tags_input.split(',')]
    valid_tags = set()
    
    for tag in tags_list:
        # Handle single character inputs
        if tag == 'W':
            valid_tags.add(TagEnum.WORK)
        elif tag == 'H':
            valid_tags.add(TagEnum.HOME)
        elif tag == 'P':
            valid_tags.add(TagEnum.PERSONAL)
        else:
            # Handle full name inputs
            found = False
            for tag_enum in TagEnum:
                if tag == tag_enum.name.upper() or tag == tag_enum.value.upper():
                    valid_tags.add(tag_enum)
                    found = True
                    break
            if not found:
                return False, set(), f"Invalid tag value: {tag}. Valid values are W/Work, H/Home, P/Personal"
    
    return True, valid_tags, ""


def validate_todo_id(todo_id: str) -> tuple[bool, int, str]:
    """
    Validates a todo ID input.
    
    Args:
        todo_id (str): The ID string to validate
        
    Returns:
        tuple[bool, int, str]: A tuple containing (is_valid, parsed_id, error_message)
    """
    try:
        parsed_id = int(todo_id)
        if parsed_id <= 0:
            return False, 0, "Todo ID must be a positive integer"
        return True, parsed_id, ""
    except ValueError:
        return False, 0, "Invalid ID format. Please enter a valid number"


