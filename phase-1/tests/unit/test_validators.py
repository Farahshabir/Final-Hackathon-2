"""
Unit tests for the validators module.
"""

import unittest
from src.lib.validators import (
    validate_todo_title,
    validate_todo_description,
    validate_todo_id,
    validate_non_empty_input
)


class TestValidators(unittest.TestCase):
    
    def test_validate_todo_title_valid(self):
        """Test that valid titles pass validation."""
        # Valid title
        is_valid, error_msg = validate_todo_title("Valid Title")
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
        
        # Valid title with 100 characters
        long_title = "A" * 100
        is_valid, error_msg = validate_todo_title(long_title)
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
    
    def test_validate_todo_title_invalid(self):
        """Test that invalid titles fail validation."""
        # Empty title
        is_valid, error_msg = validate_todo_title("")
        self.assertFalse(is_valid)
        self.assertIn("Title is required", error_msg)
        
        # Whitespace-only title
        is_valid, error_msg = validate_todo_title("   ")
        self.assertFalse(is_valid)
        self.assertIn("Title is required", error_msg)
        
        # Title with more than 100 characters
        long_title = "A" * 101
        is_valid, error_msg = validate_todo_title(long_title)
        self.assertFalse(is_valid)
        self.assertIn("Title exceeds 100 characters", error_msg)
    
    def test_validate_todo_description_valid(self):
        """Test that valid descriptions pass validation."""
        # Valid description
        is_valid, error_msg = validate_todo_description("Valid Description")
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
        
        # Valid description with 500 characters
        long_desc = "A" * 500
        is_valid, error_msg = validate_todo_description(long_desc)
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
        
        # None description (valid)
        is_valid, error_msg = validate_todo_description(None)
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
    
    def test_validate_todo_description_invalid(self):
        """Test that invalid descriptions fail validation."""
        # Description with more than 500 characters
        long_desc = "A" * 501
        is_valid, error_msg = validate_todo_description(long_desc)
        self.assertFalse(is_valid)
        self.assertIn("Description exceeds 500 characters", error_msg)
    
    def test_validate_todo_id_valid(self):
        """Test that valid IDs pass validation."""
        # Valid positive integer ID
        is_valid, parsed_id, error_msg = validate_todo_id("123")
        self.assertTrue(is_valid)
        self.assertEqual(parsed_id, 123)
        self.assertEqual(error_msg, "")
        
        # Valid single digit ID
        is_valid, parsed_id, error_msg = validate_todo_id("1")
        self.assertTrue(is_valid)
        self.assertEqual(parsed_id, 1)
        self.assertEqual(error_msg, "")
    
    def test_validate_todo_id_invalid(self):
        """Test that invalid IDs fail validation."""
        # Zero ID
        is_valid, parsed_id, error_msg = validate_todo_id("0")
        self.assertFalse(is_valid)
        self.assertEqual(parsed_id, 0)
        self.assertIn("positive integer", error_msg)
        
        # Negative ID
        is_valid, parsed_id, error_msg = validate_todo_id("-5")
        self.assertFalse(is_valid)
        self.assertEqual(parsed_id, 0)
        self.assertIn("positive integer", error_msg)
        
        # Non-numeric ID
        is_valid, parsed_id, error_msg = validate_todo_id("abc")
        self.assertFalse(is_valid)
        self.assertEqual(parsed_id, 0)
        self.assertIn("Invalid ID format", error_msg)
        
        # Float ID
        is_valid, parsed_id, error_msg = validate_todo_id("1.5")
        self.assertFalse(is_valid)
        self.assertEqual(parsed_id, 0)
        self.assertIn("Invalid ID format", error_msg)
    
    def test_validate_non_empty_input_valid(self):
        """Test that non-empty inputs pass validation."""
        # Valid non-empty string
        is_valid, error_msg = validate_non_empty_input("Valid Input", "Field Name")
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
        
        # Valid string with whitespace
        is_valid, error_msg = validate_non_empty_input("  Valid Input  ", "Field Name")
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
    
    def test_validate_non_empty_input_invalid(self):
        """Test that empty inputs fail validation."""
        # Empty string
        is_valid, error_msg = validate_non_empty_input("", "Field Name")
        self.assertFalse(is_valid)
        self.assertIn("cannot be empty", error_msg)
        
        # Whitespace-only string
        is_valid, error_msg = validate_non_empty_input("   ", "Field Name")
        self.assertFalse(is_valid)
        self.assertIn("cannot be empty", error_msg)


if __name__ == '__main__':
    unittest.main()