# Data Model: Console Todo Application

## Entities

### TodoItem
Represents a single todo item with properties as defined in the specification.

**Attributes**:
- `id` (int): Unique identifier for the todo item (auto-generated)
- `title` (str): Required title of the todo item (non-empty, max 100 characters)
- `description` (str): Optional description of the todo item (nullable, max 500 characters)
- `is_completed` (bool): Flag indicating whether the todo is completed (default: False)
- `created_at` (datetime): Timestamp when the todo was created (auto-generated)

**Validation Rules**:
- Title must be non-empty and have at least 1 character
- Title must not exceed 100 characters
- Description, if provided, must not exceed 500 characters
- ID must be unique within the application session

**State Transitions**:
- New TodoItem: `is_completed` = False
- Completed TodoItem: `is_completed` = True (via update operation)
- Deleted TodoItem: Instance removed from storage

## TodoList
Collection of TodoItem objects with methods for managing the collection.

**Methods**:
- `add_item(title: str, description: str = None) -> TodoItem`: Creates and adds a new TodoItem
- `get_all_items() -> List[TodoItem]`: Returns all TodoItems in the collection
- `get_item_by_id(id: int) -> TodoItem`: Returns a specific TodoItem by ID or raises exception
- `update_item(id: int, title: str = None, description: str = None, is_completed: bool = None) -> TodoItem`: Updates properties of a TodoItem
- `delete_item(id: int) -> bool`: Removes a TodoItem from the collection
- `get_completed_items() -> List[TodoItem]`: Returns only completed TodoItems
- `get_pending_items() -> List[TodoItem]`: Returns only pending TodoItems

**Constraints**:
- IDs must remain unique across all operations
- Operations must maintain data integrity
- No persistence outside of application memory