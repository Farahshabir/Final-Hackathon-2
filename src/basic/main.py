"""
Basic CLI interface and menu system for the Todo application.
"""

import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService
from src.lib.validators import validate_todo_title, validate_todo_description, validate_todo_id
from src.lib.errors import TodoNotFoundError, ValidationError


class TodoApp:
    """
    Main CLI application class that handles user interactions and orchestrates
    the todo operations using the TodoService.
    """
    
    def __init__(self):
        """Initializes the TodoApp with a TodoService instance."""
        self.service = TodoService()
    
    def display_menu(self):
        """Displays the main menu options to the user."""
        print("\n" + "="*40)
        print("Todo Application Menu:")
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Exit")
        print("="*40)
    
    def run(self):
        """Runs the main application loop."""
        print("Welcome to the Todo Application!")
        
        while True:
            self.display_menu()
            choice = input("Choose an option (1-5): ").strip()
            
            if choice == '1':
                self.add_todo()
            elif choice == '2':
                self.view_todos()
            elif choice == '3':
                self.update_todo()
            elif choice == '4':
                self.delete_todo()
            elif choice == '5':
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Error: Invalid option. Please choose a number between 1 and 5.")
    
    def add_todo(self):
        """Handles adding a new todo item."""
        print("\n--- Add a New Todo ---")
        
        # Get title
        while True:
            title = input("Enter the title (required, max 100 characters): ").strip()
            is_valid, error_msg = validate_todo_title(title)
            if is_valid:
                break
            else:
                print(f"Error: {error_msg}")
        
        # Get description (optional)
        description_input = input("Enter the description (optional, max 500 characters, press Enter to skip): ").strip()
        description = description_input if description_input else None
        
        if description:
            is_valid, error_msg = validate_todo_description(description)
            if not is_valid:
                print(f"Error: {error_msg}")
                return
        
        try:
            new_todo = self.service.add_item(title, description)
            print(f"Success: Todo added with ID #{new_todo.id}")
        except ValidationError as e:
            print(f"Error: {e}")
    
    def view_todos(self):
        """Handles viewing all todo items."""
        print("\n--- All Todos ---")
        todos = self.service.get_all_items()
        
        if not todos:
            print("No todos found.")
            return
        
        # Print header
        print(f"{'ID':<4} {'Status':<8} {'Title':<20} {'Description'}")
        print("-" * 60)
        
        # Print each todo
        for todo in todos:
            status = "✓" if todo.is_completed else "○"
            desc = todo.description if todo.description else ""
            
            # Truncate long titles/descriptions for display
            title_display = (todo.title[:17] + "...") if len(todo.title) > 20 else todo.title
            desc_display = (desc[:25] + "...") if len(desc) > 25 else desc
            
            print(f"{todo.id:<4} {status:<8} {title_display:<20} {desc_display}")
    
    def update_todo(self):
        """Handles updating an existing todo item."""
        print("\n--- Update a Todo ---")
        
        # Get todo ID
        id_input = input("Enter the ID of the todo to update: ").strip()
        is_valid, todo_id, error_msg = validate_todo_id(id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return
        
        try:
            # Get the current todo
            current_todo = self.service.get_item_by_id(todo_id)
            print(f"Current todo: {current_todo}")
            
            # Ask what to update
            print("\nWhat would you like to update?")
            print("1. Title")
            print("2. Description")
            print("3. Completion status")
            print("4. Multiple fields")
            
            update_choice = input("Choose an option (1-4): ").strip()
            
            title = None
            description = None
            is_completed = None
            
            if update_choice in ['1', '4']:
                new_title = input(f"Enter new title (current: '{current_todo.title}', press Enter to keep current): ").strip()
                if new_title:
                    is_valid, error_msg = validate_todo_title(new_title)
                    if not is_valid:
                        print(f"Error: {error_msg}")
                        return
                    title = new_title
            
            if update_choice in ['2', '4']:
                new_desc = input(f"Enter new description (current: '{current_todo.description or ''}', press Enter to keep current): ").strip()
                if new_desc != '':  # Allow empty string to mean no change
                    if new_desc == '':
                        description = None
                    else:
                        is_valid, error_msg = validate_todo_description(new_desc)
                        if not is_valid:
                            print(f"Error: {error_msg}")
                            return
                        description = new_desc
            
            if update_choice in ['3', '4']:
                current_status = "completed" if current_todo.is_completed else "pending"
                status_choice = input(f"Set as completed? Current: {current_status} (y/n, press Enter to keep current): ").strip().lower()
                if status_choice in ['y', 'yes']:
                    is_completed = True
                elif status_choice in ['n', 'no']:
                    is_completed = False
                # If neither y nor n, keep current status (is_completed remains None)
            
            # Perform the update
            updated_todo = self.service.update_item(
                todo_id, 
                title=title,
                description=description,
                is_completed=is_completed
            )
            
            print(f"Success: Todo #{updated_todo.id} updated successfully")
            
        except TodoNotFoundError as e:
            print(f"Error: {e}")
        except ValidationError as e:
            print(f"Error: {e}")
    
    def delete_todo(self):
        """Handles deleting a todo item."""
        print("\n--- Delete a Todo ---")
        
        # Get todo ID
        id_input = input("Enter the ID of the todo to delete: ").strip()
        is_valid, todo_id, error_msg = validate_todo_id(id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return
        
        try:
            # Confirm deletion
            todo = self.service.get_item_by_id(todo_id)
            print(f"You are about to delete: {todo}")
            confirm = input("Are you sure? (y/n): ").strip().lower()
            
            if confirm in ['y', 'yes']:
                self.service.delete_item(todo_id)
                print(f"Success: Todo #{todo_id} deleted successfully")
            else:
                print("Deletion cancelled.")
                
        except TodoNotFoundError as e:
            print(f"Error: {e}")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()