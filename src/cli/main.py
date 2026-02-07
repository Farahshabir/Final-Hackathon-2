"""
Unified CLI interface and menu system for the Todo Application with all functionality levels.
"""

import sys
import os
from datetime import datetime, timedelta
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService
from src.lib.validators import (
    validate_todo_title, validate_todo_description, validate_todo_id,
    validate_todo_priority, validate_todo_tags
)
from src.lib.errors import TodoNotFoundError, ValidationError
from src.models.todo_item import TodoItem, PriorityEnum, TagEnum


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
        print("\n" + "="*60)
        print("Unified Todo Application Menu:")
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Search todos by keyword")
        print("6. Filter todos (by status, priority, tags)")
        print("7. Sort todos (by priority, date, or alphabetically)")
        print("8. Mark todo as completed")
        print("9. Exit")
        print("="*60)
    
    def run(self):
        """Runs the main application loop."""
        print("Welcome to the Unified Todo Application!")
        print("This version includes all functionality from basic, intermediate, and advanced levels.")
        
        while True:
            self.display_menu()
            choice = input("Choose an option (1-9): ").strip()
            
            if choice == '1':
                self.add_todo()
            elif choice == '2':
                self.view_todos()
            elif choice == '3':
                self.update_todo()
            elif choice == '4':
                self.delete_todo()
            elif choice == '5':
                self.search_todos()
            elif choice == '6':
                self.filter_todos()
            elif choice == '7':
                self.sort_todos()
            elif choice == '8':
                self.mark_todo_completed()
            elif choice == '9':
                print("Thank you for using the Unified Todo Application. Goodbye!")
                break
            else:
                print("Error: Invalid option. Please choose a number between 1 and 9.")
    
    def add_todo(self):
        """Handles adding a new todo item with all available functionality."""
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
        
        # Get priority (if available)
        print("Select priority level (optional):")
        print("H - High")
        print("M - Medium (default)")
        print("L - Low")
        priority_input = input("Enter priority (H/M/L, press Enter for default): ").strip()
        priority = None
        if priority_input:
            if not priority_input:
                priority_input = 'M'  # Default to Medium if empty input after prompting
            
            is_valid, priority, error_msg = validate_todo_priority(priority_input)
            if not is_valid:
                print(f"Error: {error_msg}")
                return
        else:
            priority = PriorityEnum.MEDIUM  # Default priority
        
        # Get tags (optional)
        print("Enter tags (optional):")
        print("Use single letters: W - Work, H - Home, P - Personal")
        print("Multiple tags can be entered separated by commas (e.g., W,H,P)")
        tags_input = input("Enter tags (press Enter to skip): ").strip()
        
        if tags_input:
            is_valid, tags, error_msg = validate_todo_tags(tags_input)
            if not is_valid:
                print(f"Error: {error_msg}")
                return
        else:
            tags = set()  # Empty set if no tags provided
        
        try:
            new_todo = self.service.add_item(
                title, 
                description, 
                priority, 
                tags
            )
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
        print(f"{'ID':<4} {'Status':<8} {'Priority':<8} {'Tags':<10} {'Title':<20} {'Description'}")
        print("-" * 60)
        
        # Print each todo
        for todo in todos:
            status = "✓" if todo.is_completed else "○"
            priority_char = todo.priority.name[0] if hasattr(todo, 'priority') else "M"  # H for High, M for Medium, L for Low
            tags_str = ",".join([tag.name[0] for tag in todo.tags]) if hasattr(todo, 'tags') and todo.tags else ""
            desc = todo.description if todo.description else ""

            # Truncate long titles/descriptions for display
            title_display = (todo.title[:17] + "...") if len(todo.title) > 20 else todo.title
            desc_display = (desc[:25] + "...") if len(desc) > 25 else desc

            print(f"{todo.id:<4} {status:<8} {priority_char:<8} {tags_str:<10} {title_display:<20} {desc_display}")
    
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
            print("3. Priority")
            print("4. Tags")
            print("5. Completion status")
            print("6. Multiple fields")

            update_choice = input("Choose an option (1-6): ").strip()

            title = None
            description = None
            priority = None
            tags = None
            is_completed = None

            if update_choice in ['1', '6']:
                new_title = input(f"Enter new title (current: '{current_todo.title}', press Enter to keep current): ").strip()
                if new_title:
                    is_valid, error_msg = validate_todo_title(new_title)
                    if not is_valid:
                        print(f"Error: {error_msg}")
                        return
                    title = new_title

            if update_choice in ['2', '6']:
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

            if update_choice in ['3', '6']:
                print("Select new priority level:")
                print("H - High")
                print("M - Medium")
                print("L - Low")
                priority_input = input(f"Enter priority (current: {current_todo.priority.name[0] if hasattr(current_todo, 'priority') else 'M'}, press Enter to keep current): ").strip()
                if priority_input:
                    is_valid, priority, error_msg = validate_todo_priority(priority_input)
                    if not is_valid:
                        print(f"Error: {error_msg}")
                        return

            if update_choice in ['4', '6']:
                print("Enter new tags:")
                print("Use single letters: W - Work, H - Home, P - Personal")
                print("Multiple tags can be entered separated by commas (e.g., W,H,P)")
                tags_input = input(f"Enter tags (current: {','.join([tag.name[0] for tag in current_todo.tags]) if hasattr(current_todo, 'tags') else 'None'}, press Enter to keep current): ").strip()
                if tags_input:
                    is_valid, tags, error_msg = validate_todo_tags(tags_input)
                    if not is_valid:
                        print(f"Error: {error_msg}")
                        return

            if update_choice in ['5', '6']:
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
                priority=priority,
                tags=tags,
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
    
    def search_todos(self):
        """Handles searching todos by keyword."""
        print("\n--- Search Todos by Keyword ---")

        keyword = input("Enter keyword to search for: ").strip()
        if not keyword:
            print("No keyword provided. Showing all todos.")
            self.view_todos()
            return

        results = self.service.search_items(keyword)

        if not results:
            print("No todos match your search query.")
            return

        print(f"\n--- Search Results for '{keyword}' ---")
        print(f"{'ID':<4} {'Status':<8} {'Priority':<8} {'Tags':<10} {'Title':<20} {'Description'}")
        print("-" * 60)

        for todo in results:
            status = "✓" if todo.is_completed else "○"
            priority_char = todo.priority.name[0] if hasattr(todo, 'priority') else "M"  # H for High, M for Medium, L for Low
            tags_str = ",".join([tag.name[0] for tag in todo.tags]) if hasattr(todo, 'tags') and todo.tags else ""
            desc = todo.description if todo.description else ""

            # Truncate long titles/descriptions for display
            title_display = (todo.title[:17] + "...") if len(todo.title) > 20 else todo.title
            desc_display = (desc[:25] + "...") if len(desc) > 25 else desc

            print(f"{todo.id:<4} {status:<8} {priority_char:<8} {tags_str:<10} {title_display:<20} {desc_display}")
    
    def filter_todos(self):
        """Handles filtering todos by various criteria."""
        print("\n--- Filter Todos ---")
        print("Filter by:")
        print("1. Status (completed/pending)")
        print("2. Priority")
        print("3. Tags")

        filter_choice = input("Choose an option (1-3): ").strip()

        if filter_choice == '1':
            print("Show:")
            print("C - Completed todos")
            print("P - Pending todos")
            status_choice = input("Enter status (C/P): ").strip().lower()
            if status_choice in ['c', 'completed']:
                results = self.service.get_completed_items()
                print(f"\n--- Completed Todos ---")
            elif status_choice in ['p', 'pending']:
                results = self.service.get_pending_items()
                print(f"\n--- Pending Todos ---")
            else:
                print("Invalid choice. Showing all todos.")
                self.view_todos()
                return

        elif filter_choice == '2':
            print("Select priority level:")
            print("H - High")
            print("M - Medium")
            print("L - Low")
            priority_input = input("Enter priority: ").strip()

            is_valid, priority, error_msg = validate_todo_priority(priority_input)
            if not is_valid:
                print(f"Error: {error_msg}")
                return

            results = self.service.filter_by_priority(priority)
            print(f"\n--- Todos with {priority.value} Priority ---")

        elif filter_choice == '3':
            print("Enter tags to filter by:")
            print("Use single letters: W - Work, H - Home, P - Personal")
            print("Multiple tags can be entered separated by commas (e.g., W,H,P)")
            tags_input = input("Enter tags: ").strip()

            if not tags_input:
                print("No tags provided. Showing all todos.")
                self.view_todos()
                return

            is_valid, tags, error_msg = validate_todo_tags(tags_input)
            if not is_valid:
                print(f"Error: {error_msg}")
                return

            results = self.service.filter_by_tags(tags)
            print(f"\n--- Todos with Tags {', '.join([tag.value for tag in tags])} ---")
        else:
            print("Invalid choice. Showing all todos.")
            self.view_todos()
            return

        if not results:
            print("No todos match your filter criteria.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<8} {'Tags':<10} {'Title':<20} {'Description'}")
        print("-" * 60)

        for todo in results:
            status = "✓" if todo.is_completed else "○"
            priority_char = todo.priority.name[0] if hasattr(todo, 'priority') else "M"  # H for High, M for Medium, L for Low
            tags_str = ",".join([tag.name[0] for tag in todo.tags]) if hasattr(todo, 'tags') and todo.tags else ""
            desc = todo.description if todo.description else ""

            # Truncate long titles/descriptions for display
            title_display = (todo.title[:17] + "...") if len(todo.title) > 20 else todo.title
            desc_display = (desc[:25] + "...") if len(desc) > 25 else desc

            print(f"{todo.id:<4} {status:<8} {priority_char:<8} {tags_str:<10} {title_display:<20} {desc_display}")
    
    def sort_todos(self):
        """Handles sorting todos by various criteria."""
        print("\n--- Sort Todos ---")
        print("Sort by:")
        print("1. Priority (High to Low)")
        print("2. Creation Date (Oldest to Newest)")
        print("3. Alphabetically (by title)")

        sort_choice = input("Choose an option (1-3): ").strip()

        if sort_choice == '1':
            results = self.service.sort_by_priority()
            print(f"\n--- Todos Sorted by Priority (High to Low) ---")
        elif sort_choice == '2':
            results = self.service.sort_by_date()
            print(f"\n--- Todos Sorted by Creation Date (Oldest to Newest) ---")
        elif sort_choice == '3':
            results = self.service.sort_alphabetically()
            print(f"\n--- Todos Sorted Alphabetically ---")
        else:
            print("Invalid choice. Showing all todos.")
            self.view_todos()
            return

        if not results:
            print("No todos to display.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<8} {'Tags':<10} {'Title':<20} {'Description'}")
        print("-" * 60)

        for todo in results:
            status = "✓" if todo.is_completed else "○"
            priority_char = todo.priority.name[0] if hasattr(todo, 'priority') else "M"  # H for High, M for Medium, L for Low
            tags_str = ",".join([tag.name[0] for tag in todo.tags]) if hasattr(todo, 'tags') and todo.tags else ""
            desc = todo.description if todo.description else ""

            # Truncate long titles/descriptions for display
            title_display = (todo.title[:17] + "...") if len(todo.title) > 20 else todo.title
            desc_display = (desc[:25] + "...") if len(desc) > 25 else desc

            print(f"{todo.id:<4} {status:<8} {priority_char:<8} {tags_str:<10} {title_display:<20} {desc_display}")
    
    def mark_todo_completed(self):
        """Handles marking a todo as completed."""
        print("\n--- Mark Todo as Completed ---")

        # Get todo ID
        id_input = input("Enter the ID of the todo to mark as completed: ").strip()
        is_valid, todo_id, error_msg = validate_todo_id(id_input)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        try:
            # Mark as completed
            completed_todo = self.service.mark_completed(todo_id)
            print(f"Success: Todo #{completed_todo.id} marked as completed")

        except TodoNotFoundError as e:
            print(f"Error: {e}")
        except ValidationError as e:
            print(f"Error: {e}")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()