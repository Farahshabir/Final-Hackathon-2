"""
Unit tests for the TodoItem model with priority and tags.
"""

import unittest
from datetime import datetime
from src.models.todo_item import TodoItem, PriorityEnum, TagEnum


class TestTodoItem(unittest.TestCase):
    
    def test_create_todo_item_with_required_fields_only(self):
        """Test creating a TodoItem with required fields only."""
        item = TodoItem(id=1, title="Test Title")
        
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test Title")
        self.assertIsNone(item.description)
        self.assertEqual(item.priority, PriorityEnum.MEDIUM)  # Default priority
        self.assertEqual(item.tags, set())  # Default empty set of tags
        self.assertFalse(item.is_completed)
        self.assertIsInstance(item.created_at, datetime)
    
    def test_create_todo_item_with_all_fields(self):
        """Test creating a TodoItem with all fields."""
        tags_set = {TagEnum.WORK, TagEnum.PERSONAL}
        item = TodoItem(
            id=1, 
            title="Test Title", 
            description="Test Description", 
            priority=PriorityEnum.HIGH,
            tags=tags_set
        )
        
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test Title")
        self.assertEqual(item.description, "Test Description")
        self.assertEqual(item.priority, PriorityEnum.HIGH)
        self.assertEqual(item.tags, tags_set)
        self.assertFalse(item.is_completed)
        self.assertIsInstance(item.created_at, datetime)
    
    def test_create_todo_item_empty_title_raises_error(self):
        """Test that creating a TodoItem with empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title="")
        
        self.assertIn("Title is required", str(context.exception))
    
    def test_create_todo_item_whitespace_only_title_raises_error(self):
        """Test that creating a TodoItem with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title="   ")
        
        self.assertIn("Title is required", str(context.exception))
    
    def test_create_todo_item_excessively_long_title_raises_error(self):
        """Test that creating a TodoItem with title exceeding 100 chars raises ValueError."""
        long_title = "A" * 101
        
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title=long_title)
        
        self.assertIn("Title exceeds 100 characters", str(context.exception))
    
    def test_create_todo_item_excessively_long_description_raises_error(self):
        """Test that creating a TodoItem with description exceeding 500 chars raises ValueError."""
        long_description = "A" * 501
        
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title="Test", description=long_description)
        
        self.assertIn("Description exceeds 500 characters", str(context.exception))
    
    def test_create_todo_item_invalid_priority_raises_error(self):
        """Test that creating a TodoItem with invalid priority raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title="Test", priority="invalid_priority")
        
        self.assertIn("Priority must be a valid PriorityEnum value", str(context.exception))
    
    def test_create_todo_item_invalid_tag_raises_error(self):
        """Test that creating a TodoItem with invalid tag raises ValueError."""
        invalid_tags = {"INVALID_TAG"}
        
        with self.assertRaises(ValueError) as context:
            TodoItem(id=1, title="Test", tags=invalid_tags)
        
        self.assertIn("All tags must be valid TagEnum values", str(context.exception))
    
    def test_update_todo_item(self):
        """Test updating a TodoItem's properties."""
        tags_set = {TagEnum.WORK}
        item = TodoItem(
            id=1, 
            title="Original Title", 
            description="Original Description", 
            priority=PriorityEnum.LOW,
            tags=tags_set
        )
        
        new_tags_set = {TagEnum.HOME, TagEnum.PERSONAL}
        item.update(
            title="New Title", 
            description="New Description", 
            priority=PriorityEnum.HIGH,
            tags=new_tags_set,
            is_completed=True
        )
        
        self.assertEqual(item.title, "New Title")
        self.assertEqual(item.description, "New Description")
        self.assertEqual(item.priority, PriorityEnum.HIGH)
        self.assertEqual(item.tags, new_tags_set)
        self.assertTrue(item.is_completed)
    
    def test_update_todo_item_partial(self):
        """Test updating only some properties of a TodoItem."""
        tags_set = {TagEnum.WORK}
        item = TodoItem(
            id=1, 
            title="Original Title", 
            description="Original Description", 
            priority=PriorityEnum.LOW,
            tags=tags_set,
            is_completed=False
        )
        
        item.update(is_completed=True)  # Only update completion status
        
        self.assertEqual(item.title, "Original Title")  # Should remain unchanged
        self.assertEqual(item.description, "Original Description")  # Should remain unchanged
        self.assertEqual(item.priority, PriorityEnum.LOW)  # Should remain unchanged
        self.assertEqual(item.tags, tags_set)  # Should remain unchanged
        self.assertTrue(item.is_completed)  # Should be updated
    
    def test_to_dict_method(self):
        """Test converting TodoItem to dictionary."""
        tags_set = {TagEnum.WORK, TagEnum.HOME}
        item = TodoItem(
            id=1, 
            title="Test Title", 
            description="Test Description", 
            priority=PriorityEnum.HIGH,
            tags=tags_set,
            is_completed=True
        )
        
        result = item.to_dict()
        
        expected = {
            'id': 1,
            'title': "Test Title",
            'description': "Test Description",
            'priority': "High",  # Value of PriorityEnum.HIGH
            'tags': ["Home", "Work"],  # Values of TagEnum.HOME and TagEnum.WORK (sorted alphabetically)
            'is_completed': True,
            'created_at': item.created_at.isoformat()
        }
        
        self.assertEqual(result, expected)
    
    def test_repr_method(self):
        """Test string representation of TodoItem."""
        # Test with incomplete item
        tags_set = {TagEnum.WORK}
        item = TodoItem(
            id=1, 
            title="Test Title", 
            priority=PriorityEnum.HIGH,
            tags=tags_set
        )
        repr_str = repr(item)
        
        self.assertIn("[○]", repr_str)  # Should show incomplete status
        self.assertIn("1", repr_str)  # Should show ID
        self.assertIn("[H]", repr_str)  # Should show High priority (first letter)
        self.assertIn("[W]", repr_str)  # Should show Work tag (first letter)
        self.assertIn("Test Title", repr_str)  # Should show title
        
        # Test with completed item
        item.is_completed = True
        repr_str = repr(item)
        
        self.assertIn("[✓]", repr_str)  # Should show completed status


if __name__ == '__main__':
    unittest.main()