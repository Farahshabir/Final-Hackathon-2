"""
Reminder/notification logic for the Todo application.
"""

from datetime import datetime, timedelta
from typing import List
from .models.todo_item import TodoItem


class ReminderHandler:
    """
    Handles reminder and notification logic for todo items based on due dates.
    """
    
    def __init__(self):
        """Initializes the ReminderHandler."""
        pass
    
    def get_overdue_todos(self, todos: List[TodoItem]) -> List[TodoItem]:
        """
        Returns all todos that are overdue (past their due date and not completed).
        
        Args:
            todos (List[TodoItem]): List of todos to check for overdue status
            
        Returns:
            List[TodoItem]: List of overdue todos
        """
        current_time = datetime.now()
        overdue_todos = []
        
        for todo in todos:
            if (todo.due_date and 
                todo.due_date < current_time and 
                not todo.is_completed):
                overdue_todos.append(todo)
        
        return overdue_todos
    
    def get_upcoming_todos(self, todos: List[TodoItem], within_days: int = 7) -> List[TodoItem]:
        """
        Returns all todos that are due within the specified number of days.
        
        Args:
            todos (List[TodoItem]): List of todos to check for upcoming status
            within_days (int): Number of days to look ahead (default: 7)
            
        Returns:
            List[TodoItem]: List of upcoming todos
        """
        current_time = datetime.now()
        future_time = current_time + timedelta(days=within_days)
        upcoming_todos = []
        
        for todo in todos:
            if (todo.due_date and 
                current_time <= todo.due_date <= future_time and 
                not todo.is_completed):
                upcoming_todos.append(todo)
        
        return upcoming_todos
    
    def get_imminent_reminders(self, todos: List[TodoItem], within_hours: int = 24) -> List[TodoItem]:
        """
        Returns all todos with due dates coming up within the specified hours.
        
        Args:
            todos (List[TodoItem]): List of todos to check for imminent due dates
            within_hours (int): Number of hours to look ahead (default: 24)
            
        Returns:
            List[TodoItem]: List of todos with imminent due dates
        """
        current_time = datetime.now()
        future_time = current_time + timedelta(hours=within_hours)
        imminent_todos = []
        
        for todo in todos:
            if (todo.due_date and 
                current_time <= todo.due_date <= future_time and 
                not todo.is_completed):
                imminent_todos.append(todo)
        
        return imminent_todos
    
    def check_and_trigger_reminders(self, todos: List[TodoItem]) -> List[TodoItem]:
        """
        Checks all todos and returns those that need reminders triggered.
        This includes overdue items and items due soon.
        
        Args:
            todos (List[TodoItem]): List of todos to check for reminders
            
        Returns:
            List[TodoItem]: List of todos that need reminder notifications
        """
        # Combine overdue and imminent todos for notification
        overdue = self.get_overdue_todos(todos)
        imminent = self.get_imminent_reminders(todos, within_hours=24)
        
        # Combine and remove duplicates
        all_reminder_todos = list(set(overdue + imminent))
        
        return all_reminder_todos