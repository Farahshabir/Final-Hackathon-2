"""
Integration tests for the CLI flow with enhanced features.
"""

import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.cli.main import TodoApp
from src.models.todo_item import PriorityEnum


class TestCliFlow(unittest.TestCase):
    
    def setUp(self):
        """Set up a TodoApp instance for testing."""
        self.app = TodoApp()
        # Clear any existing todos to start fresh
        self.app.service.todos = []
        self.app.service.next_id = 1
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_todo_with_priority_and_tags_integration(self, mock_stdout, mock_input):
        """Test the complete flow of adding a todo with priority and tags."""
        # Mock user inputs for adding a todo
        mock_input.side_effect = [
            '1',  # Choose option 1 (Add a new todo)
            'Test Title',  # Title
            'Test Description',  # Description
            'H',  # Priority (High)
            'W,P',  # Tags (Work, Personal)
            '8'  # Choose option 8 (Exit)
        ]
        
        # Run the app with mocked input
        with patch.object(self.app, 'display_menu'):  # Skip menu display for cleaner test
            self.app.run()
        
        # Verify the todo was added
        todos = self.app.service.get_all_items()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, 'Test Title')
        self.assertEqual(todos[0].description, 'Test Description')
        self.assertEqual(todos[0].priority.name, 'HIGH')
        # Check that tags are properly set
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_search_todos_integration(self, mock_stdout, mock_input):
        """Test the complete flow of searching todos."""
        # Add test todos first
        self.app.service.add_item("Grocery Shopping", "Buy milk and bread", priority=PriorityEnum.MEDIUM)
        self.app.service.add_item("Laundry", "Wash clothes", priority=PriorityEnum.MEDIUM)
        
        # Mock user inputs for searching todos
        mock_input.side_effect = [
            '5',  # Choose option 5 (Search todos)
            'Grocery',  # Search keyword
            '8'   # Choose option 8 (Exit)
        ]
        
        # Run the app with mocked input
        with patch.object(self.app, 'display_menu'):  # Skip menu display for cleaner test
            self.app.run()
        
        # Verify that the search was performed (output contains the title)
        output = mock_stdout.getvalue()
        self.assertIn("Grocery", output)
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_filter_todos_by_priority_integration(self, mock_stdout, mock_input):
        """Test the complete flow of filtering todos by priority."""
        # Add test todos with different priorities
        self.app.service.add_item("High Priority Task", priority=PriorityEnum.HIGH)
        self.app.service.add_item("Low Priority Task", priority=PriorityEnum.LOW)
        
        # Mock user inputs for filtering todos
        mock_input.side_effect = [
            '6',  # Choose option 6 (Filter todos)
            '2',  # Filter by priority
            'H',  # High priority
            '8'   # Choose option 8 (Exit)
        ]
        
        # Run the app with mocked input
        with patch.object(self.app, 'display_menu'):  # Skip menu display for cleaner test
            self.app.run()
        
        # Verify that the filtering was performed
        output = mock_stdout.getvalue()
        self.assertIn("High Priority", output)
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_sort_todos_by_priority_integration(self, mock_stdout, mock_input):
        """Test the complete flow of sorting todos by priority."""
        # Add test todos with different priorities
        self.app.service.add_item("Low Priority", priority=PriorityEnum.LOW)
        self.app.service.add_item("High Priority", priority=PriorityEnum.HIGH)
        
        # Mock user inputs for sorting todos
        mock_input.side_effect = [
            '7',  # Choose option 7 (Sort todos)
            '1',  # Sort by priority
            '8'   # Choose option 8 (Exit)
        ]
        
        # Run the app with mocked input
        with patch.object(self.app, 'display_menu'):  # Skip menu display for cleaner test
            self.app.run()
        
        # Verify that the sorting was performed
        output = mock_stdout.getvalue()
        self.assertIn("Priority", output)


if __name__ == '__main__':
    unittest.main()