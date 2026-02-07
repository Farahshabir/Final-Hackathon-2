"""
Recurrence engine for handling the automatic rescheduling of recurring tasks.
"""

from datetime import datetime, timedelta
from typing import List
from src.models.todo_item import TodoItem
from src.models.recurrence_rule import RecurrenceRule, FrequencyEnum, EndTypeEnum


class RecurrenceEngine:
    """
    Engine that handles the automatic rescheduling of recurring tasks based on their recurrence rules.
    """
    
    def __init__(self):
        """Initializes the RecurrenceEngine."""
        pass
    
    def generate_next_occurrence(self, original_todo: TodoItem) -> TodoItem:
        """
        Generates the next occurrence of a recurring todo based on its recurrence rule.
        
        Args:
            original_todo (TodoItem): The original todo item that was completed
            
        Returns:
            TodoItem: A new TodoItem with updated properties based on the recurrence rule
        """
        if not original_todo.recurrence_rule:
            raise ValueError("Cannot generate next occurrence for a non-recurring todo")
        
        recurrence_rule = original_todo.recurrence_rule
        
        # Calculate the next due date based on the recurrence rule
        next_due_date = self.calculate_next_due_date(original_todo.due_date, recurrence_rule)
        
        # Create a new ID for the next occurrence
        # In a real implementation, this would need to coordinate with the TodoService to get the next available ID
        # For now, we'll use a placeholder ID that should be updated by the service
        next_id = -1  # Placeholder - will be set by the service
        
        # Create a new TodoItem with the same properties as the original
        next_todo = TodoItem(
            id=next_id,
            title=original_todo.title,
            description=original_todo.description,
            priority=original_todo.priority,
            tags=original_todo.tags,
            is_completed=False,  # New occurrence is not completed
            due_date=next_due_date,
            recurrence_rule=original_todo.recurrence_rule  # Carry over the recurrence rule
        )
        
        return next_todo
    
    def calculate_next_due_date(self, current_due_date: datetime, recurrence_rule: RecurrenceRule) -> datetime:
        """
        Calculates the next due date based on the current due date and recurrence rule.
        
        Args:
            current_due_date (datetime): The current due date
            recurrence_rule (RecurrenceRule): The recurrence rule to apply
            
        Returns:
            datetime: The calculated next due date
        """
        if not current_due_date:
            # If there's no current due date, use the current time as the starting point
            current_due_date = datetime.now()
        
        frequency = recurrence_rule.frequency
        interval = recurrence_rule.interval
        
        if frequency == FrequencyEnum.DAILY:
            return current_due_date + timedelta(days=interval)
        elif frequency == FrequencyEnum.WEEKLY:
            return current_due_date + timedelta(weeks=interval)
        elif frequency == FrequencyEnum.MONTHLY:
            # For monthly recurrence, we need to handle month boundaries carefully
            # This is a simplified approach that adds the interval number of months
            # In a production system, you'd want to handle edge cases like month lengths
            target_month = current_due_date.month + interval
            target_year = current_due_date.year
            target_day = current_due_date.day
            
            # Handle year overflow
            while target_month > 12:
                target_year += 1
                target_month -= 12
            
            # Handle day overflow (e.g., Jan 31 + 1 month should be Feb 28/29, not Mar 3)
            import calendar
            max_day_in_target_month = calendar.monthrange(target_year, target_month)[1]
            if target_day > max_day_in_target_month:
                target_day = max_day_in_target_month
            
            return current_due_date.replace(year=target_year, month=target_month, day=target_day)
        else:
            raise ValueError(f"Unsupported frequency: {frequency}")
    
    def should_generate_next_occurrence(self, completed_todo: TodoItem) -> bool:
        """
        Determines if a next occurrence should be generated for a completed todo.
        
        Args:
            completed_todo (TodoItem): The completed todo item
            
        Returns:
            bool: True if a next occurrence should be generated, False otherwise
        """
        if not completed_todo.recurrence_rule:
            return False
        
        recurrence_rule = completed_todo.recurrence_rule
        
        # If there's no end condition, always generate next occurrence
        if not recurrence_rule.end_condition:
            return True
        
        # Check if the end condition has been met
        end_condition = recurrence_rule.end_condition
        
        if end_condition.end_type == EndTypeEnum.BY_DATE:
            # If the current date is past the end date, don't generate more occurrences
            return datetime.now() < end_condition.end_value
        elif end_condition.end_type == EndTypeEnum.AFTER_OCCURRENCES:
            # This would require tracking the number of occurrences generated
            # For now, we'll assume it's not exceeded
            # In a real implementation, this would require additional state tracking
            return True
        else:
            return True  # Default to generating if end condition type is unknown

    def generate_next_occurrence(self, original_todo: TodoItem) -> TodoItem:
        """
        Generates the next occurrence of a recurring todo based on its recurrence rule.
        
        Args:
            original_todo (TodoItem): The original todo item that was completed
            
        Returns:
            TodoItem: A new TodoItem with updated properties based on the recurrence rule
        """
        if not original_todo.recurrence_rule:
            raise ValueError("Cannot generate next occurrence for a non-recurring todo")
        
        recurrence_rule = original_todo.recurrence_rule
        
        # Calculate the next due date based on the recurrence rule
        next_due_date = self.calculate_next_due_date(original_todo.due_date, recurrence_rule)
        
        # Create a new ID for the next occurrence
        # This will be set by the service when the new occurrence is added
        next_id = -1  # Placeholder - will be set by the service
        
        # Create a new TodoItem with the same properties as the original
        next_todo = TodoItem(
            id=next_id,
            title=original_todo.title,
            description=original_todo.description,
            priority=original_todo.priority,
            tags=original_todo.tags,
            is_completed=False,  # New occurrence is not completed
            due_date=next_due_date,
            recurrence_rule=original_todo.recurrence_rule  # Carry over the recurrence rule
        )
        
        return next_todo