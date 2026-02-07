"""
Unit tests for the TodoService with search, filter, and sort capabilities.
"""

import unittest
from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem, PriorityEnum, TagEnum
from src.lib.errors import TodoNotFoundError, ValidationError


class TestTodoService(unittest.TestCase):
    
    def setUp(self):
        """Set up a fresh TodoService instance for each test."""
        self.service = TodoService()
    
    def test_add_item_creates_new_todo_with_priority_and_tags(self):
        """Test that adding an item creates a new TodoItem with priority and tags."""
        title = "Test Title"
        description = "Test Description"
        priority = PriorityEnum.HIGH
        tags = {TagEnum.WORK, TagEnum.PERSONAL}
        
        item = self.service.add_item(title, description, priority, tags)
        
        self.assertIsInstance(item, TodoItem)
        self.assertEqual(item.title, title)
        self.assertEqual(item.description, description)
        self.assertEqual(item.priority, priority)
        self.assertEqual(item.tags, tags)
        self.assertFalse(item.is_completed)
        self.assertEqual(len(self.service.todos), 1)
    
    def test_add_item_assigns_unique_ids(self):
        """Test that added items get unique IDs."""
        item1 = self.service.add_item("Title 1", priority=PriorityEnum.LOW)
        item2 = self.service.add_item("Title 2", priority=PriorityEnum.HIGH)
        
        self.assertEqual(item1.id, 1)
        self.assertEqual(item2.id, 2)
        self.assertNotEqual(item1.id, item2.id)
    
    def test_get_all_items_returns_copy(self):
        """Test that get_all_items returns a copy of the internal list."""
        item1 = self.service.add_item("Title 1", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Title 2", priority=PriorityEnum.HIGH)
        
        items = self.service.get_all_items()
        
        # Modify the returned list shouldn't affect internal list
        items.clear()
        
        # Internal list should remain unchanged
        internal_items = self.service.get_all_items()
        self.assertEqual(len(internal_items), 2)
    
    def test_get_item_by_id_finds_existing_item(self):
        """Test that get_item_by_id finds an existing item."""
        item = self.service.add_item("Test Title", priority=PriorityEnum.HIGH)
        item_id = item.id
        
        found_item = self.service.get_item_by_id(item_id)
        
        self.assertEqual(found_item.id, item_id)
        self.assertEqual(found_item.title, "Test Title")
        self.assertEqual(found_item.priority, PriorityEnum.HIGH)
    
    def test_get_item_by_id_raises_error_for_nonexistent_item(self):
        """Test that get_item_by_id raises TodoNotFoundError for nonexistent item."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.service.get_item_by_id(999)
        
        self.assertEqual(str(context.exception), "Todo with ID 999 not found")
    
    def test_update_item_updates_properties(self):
        """Test that update_item updates the item's properties."""
        item = self.service.add_item(
            "Original Title", 
            "Original Description", 
            PriorityEnum.LOW, 
            {TagEnum.WORK}
        )
        item_id = item.id
        
        new_tags = {TagEnum.HOME, TagEnum.PERSONAL}
        updated_item = self.service.update_item(
            item_id, 
            title="New Title", 
            description="New Description", 
            priority=PriorityEnum.HIGH,
            tags=new_tags,
            is_completed=True
        )
        
        self.assertEqual(updated_item.title, "New Title")
        self.assertEqual(updated_item.description, "New Description")
        self.assertEqual(updated_item.priority, PriorityEnum.HIGH)
        self.assertEqual(updated_item.tags, new_tags)
        self.assertTrue(updated_item.is_completed)
    
    def test_update_item_raises_error_for_nonexistent_item(self):
        """Test that update_item raises TodoNotFoundError for nonexistent item."""
        new_tags = {TagEnum.HOME}
        with self.assertRaises(TodoNotFoundError) as context:
            self.service.update_item(999, title="New Title", tags=new_tags)
        
        self.assertEqual(str(context.exception), "Todo with ID 999 not found")
    
    def test_delete_item_removes_item(self):
        """Test that delete_item removes the item from the list."""
        item = self.service.add_item("Test Title", priority=PriorityEnum.MEDIUM)
        item_id = item.id
        
        result = self.service.delete_item(item_id)
        
        self.assertTrue(result)
        self.assertEqual(len(self.service.todos), 0)
        
        # Verify the item is gone
        with self.assertRaises(TodoNotFoundError):
            self.service.get_item_by_id(item_id)
    
    def test_delete_item_raises_error_for_nonexistent_item(self):
        """Test that delete_item raises TodoNotFoundError for nonexistent item."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.service.delete_item(999)
        
        self.assertEqual(str(context.exception), "Todo with ID 999 not found")
    
    def test_get_completed_items_returns_only_completed(self):
        """Test that get_completed_items returns only completed items."""
        item1 = self.service.add_item("Pending Item", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Completed Item", priority=PriorityEnum.HIGH)
        
        # Update item2 to be completed
        self.service.update_item(item2.id, is_completed=True)
        
        completed_items = self.service.get_completed_items()
        
        self.assertEqual(len(completed_items), 1)
        self.assertEqual(completed_items[0].id, item2.id)
        self.assertTrue(completed_items[0].is_completed)
    
    def test_get_pending_items_returns_only_pending(self):
        """Test that get_pending_items returns only pending items."""
        item1 = self.service.add_item("Pending Item", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Completed Item", priority=PriorityEnum.HIGH)
        
        # Update item2 to be completed
        self.service.update_item(item2.id, is_completed=True)
        
        pending_items = self.service.get_pending_items()
        
        self.assertEqual(len(pending_items), 1)
        self.assertEqual(pending_items[0].id, item1.id)
        self.assertFalse(pending_items[0].is_completed)
    
    def test_search_items_by_keyword_in_title(self):
        """Test that search_items finds items by keyword in title."""
        item1 = self.service.add_item("Grocery Shopping", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Laundry", priority=PriorityEnum.HIGH)
        item3 = self.service.add_item("Finish report", priority=PriorityEnum.LOW)
        
        results = self.service.search_items("grocery")
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, item1.id)
        self.assertIn("Grocery", results[0].title)
    
    def test_search_items_by_keyword_in_description(self):
        """Test that search_items finds items by keyword in description."""
        item1 = self.service.add_item("Task 1", "Need to buy groceries", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Task 2", "Do laundry", priority=PriorityEnum.HIGH)
        item3 = self.service.add_item("Task 3", "Finish report", priority=PriorityEnum.LOW)
        
        results = self.service.search_items("groceries")
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, item1.id)
        self.assertIn("groceries", results[0].description)
    
    def test_search_items_case_insensitive(self):
        """Test that search_items is case insensitive."""
        item1 = self.service.add_item("GROCERY shopping", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("laundrY", priority=PriorityEnum.HIGH)
        
        results = self.service.search_items("GroceRY")
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, item1.id)
    
    def test_filter_by_priority(self):
        """Test that filter_by_priority returns items with specified priority."""
        item1 = self.service.add_item("High Priority Task", priority=PriorityEnum.HIGH)
        item2 = self.service.add_item("Medium Priority Task", priority=PriorityEnum.MEDIUM)
        item3 = self.service.add_item("Another High Priority", priority=PriorityEnum.HIGH)
        
        high_priority_items = self.service.filter_by_priority(PriorityEnum.HIGH)
        
        self.assertEqual(len(high_priority_items), 2)
        for item in high_priority_items:
            self.assertEqual(item.priority, PriorityEnum.HIGH)
    
    def test_filter_by_status(self):
        """Test that filter_by_status returns items with specified completion status."""
        item1 = self.service.add_item("Completed Task", priority=PriorityEnum.HIGH)
        item2 = self.service.add_item("Pending Task", priority=PriorityEnum.MEDIUM)
        item3 = self.service.add_item("Another Pending", priority=PriorityEnum.LOW)
        
        # Complete the first item
        self.service.update_item(item1.id, is_completed=True)
        
        completed_items = self.service.filter_by_status(True)
        pending_items = self.service.filter_by_status(False)
        
        self.assertEqual(len(completed_items), 1)
        self.assertEqual(len(pending_items), 2)
        
        self.assertTrue(completed_items[0].is_completed)
        for item in pending_items:
            self.assertFalse(item.is_completed)
    
    def test_filter_by_tags(self):
        """Test that filter_by_tags returns items with specified tags."""
        work_tag = {TagEnum.WORK}
        home_tag = {TagEnum.HOME}
        personal_tag = {TagEnum.PERSONAL}
        
        item1 = self.service.add_item("Work Task", priority=PriorityEnum.HIGH, tags=work_tag)
        item2 = self.service.add_item("Home Task", priority=PriorityEnum.MEDIUM, tags=home_tag)
        item3 = self.service.add_item("Personal Task", priority=PriorityEnum.LOW, tags=personal_tag)
        item4 = self.service.add_item("Multi-tag Task", priority=PriorityEnum.MEDIUM, tags=work_tag.union(home_tag))
        
        # Filter by work tag
        work_items = self.service.filter_by_tags(work_tag)
        
        self.assertEqual(len(work_items), 2)  # item1 and item4 have work tag
        for item in work_items:
            self.assertIn(TagEnum.WORK, item.tags)
    
    def test_sort_by_priority(self):
        """Test that sort_by_priority sorts items by priority (High to Low)."""
        item_low = self.service.add_item("Low Priority", priority=PriorityEnum.LOW)
        item_high = self.service.add_item("High Priority", priority=PriorityEnum.HIGH)
        item_medium = self.service.add_item("Medium Priority", priority=PriorityEnum.MEDIUM)
        
        sorted_items = self.service.sort_by_priority()
        
        # Should be ordered: High, Medium, Low
        self.assertEqual(sorted_items[0].id, item_high.id)
        self.assertEqual(sorted_items[1].id, item_medium.id)
        self.assertEqual(sorted_items[2].id, item_low.id)
        
        self.assertEqual(sorted_items[0].priority, PriorityEnum.HIGH)
        self.assertEqual(sorted_items[1].priority, PriorityEnum.MEDIUM)
        self.assertEqual(sorted_items[2].priority, PriorityEnum.LOW)
    
    def test_sort_by_date(self):
        """Test that sort_by_date sorts items by creation date (oldest to newest)."""
        item1 = self.service.add_item("First Task", priority=PriorityEnum.MEDIUM)
        item2 = self.service.add_item("Second Task", priority=PriorityEnum.HIGH)
        item3 = self.service.add_item("Third Task", priority=PriorityEnum.LOW)
        
        sorted_items = self.service.sort_by_date()
        
        # Should be ordered by creation time: item1, item2, item3
        self.assertEqual(sorted_items[0].id, item1.id)
        self.assertEqual(sorted_items[1].id, item2.id)
        self.assertEqual(sorted_items[2].id, item3.id)
    
    def test_sort_alphabetically(self):
        """Test that sort_alphabetically sorts items by title (alphabetically)."""
        item_c = self.service.add_item("Zebra Task", priority=PriorityEnum.LOW)
        item_a = self.service.add_item("Apple Task", priority=PriorityEnum.HIGH)
        item_b = self.service.add_item("Banana Task", priority=PriorityEnum.MEDIUM)
        
        sorted_items = self.service.sort_alphabetically()
        
        # Should be ordered alphabetically: Apple, Banana, Zebra
        self.assertEqual(sorted_items[0].id, item_a.id)
        self.assertEqual(sorted_items[1].id, item_b.id)
        self.assertEqual(sorted_items[2].id, item_c.id)
        
        self.assertEqual(sorted_items[0].title, "Apple Task")
        self.assertEqual(sorted_items[1].title, "Banana Task")
        self.assertEqual(sorted_items[2].title, "Zebra Task")


if __name__ == '__main__':
    unittest.main()