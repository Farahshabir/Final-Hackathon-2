# Data Model: Intermediate-Level Python Console Todo App

## Entities

### TodoItem
Represents a single todo item with enhanced properties as defined in the specification.

**Attributes**:
- `id` (int): Unique identifier for the todo item (auto-generated)
- `title` (str): Required title of the todo item (non-empty, max 100 characters)
- `description` (str): Optional description of the todo item (nullable, max 500 characters)
- `priority` (PriorityEnum): Priority level of the todo item (High, Medium, Low; default: Medium)
- `tags` (set of TagEnum): Set of tags/categories for the todo item (Work, Home, Personal; default: empty set)
- `is_completed` (bool): Flag indicating whether the todo is completed (default: False)
- `created_at` (datetime): Timestamp when the todo was created (auto-generated)

**Validation Rules**:
- Title must be non-empty and have at least 1 character
- Title must not exceed 100 characters
- Description, if provided, must not exceed 500 characters
- Priority must be one of the valid enum values (High, Medium, Low)
- Tags must be from the valid enum values (Work, Home, Personal)
- ID must be unique within the application session

**State Transitions**:
- New TodoItem: `is_completed` = False, `priority` = Medium, `tags` = empty set
- Completed TodoItem: `is_completed` = True (via update operation)
- Priority updated: `priority` = new value (via update operation)
- Tags updated: `tags` = new set of tags (via update operation)
- Deleted TodoItem: Instance removed from storage

### PriorityEnum
Enumeration for priority levels.

**Values**:
- `HIGH` (or "High"): Highest priority tasks
- `MEDIUM` (or "Medium"): Normal priority tasks (default)
- `LOW` (or "Low"): Lowest priority tasks

### TagEnum
Enumeration for tag categories.

**Values**:
- `WORK` (or "Work"): Work-related tasks
- `HOME` (or "Home"): Home-related tasks
- `PERSONAL` (or "Personal"): Personal tasks

## TodoList
Enhanced collection of TodoItem objects with methods for managing the collection and supporting search, filter, and sort operations.

**Methods**:
- `add_item(title: str, description: str = None, priority: PriorityEnum = MEDIUM, tags: set = None) -> TodoItem`: Creates and adds a new TodoItem
- `get_all_items() -> List[TodoItem]`: Returns all TodoItems in the collection
- `get_item_by_id(id: int) -> TodoItem`: Returns a specific TodoItem by ID or raises exception
- `update_item(id: int, title: str = None, description: str = None, priority: PriorityEnum = None, tags: set = None, is_completed: bool = None) -> TodoItem`: Updates properties of a TodoItem
- `delete_item(id: int) -> bool`: Removes a TodoItem from the collection
- `get_completed_items() -> List[TodoItem]`: Returns only completed TodoItems
- `get_pending_items() -> List[TodoItem]`: Returns only pending TodoItems
- `search_items(keyword: str) -> List[TodoItem]`: Returns TodoItems containing the keyword in title or description
- `filter_by_priority(priority: PriorityEnum) -> List[TodoItem]`: Returns TodoItems with the specified priority
- `filter_by_status(is_completed: bool) -> List[TodoItem]`: Returns TodoItems with the specified completion status
- `filter_by_tags(tags: set) -> List[TodoItem]`: Returns TodoItems that have any of the specified tags
- `sort_by_priority() -> List[TodoItem]`: Returns TodoItems sorted by priority (High to Low)
- `sort_by_date() -> List[TodoItem]`: Returns TodoItems sorted by creation date (oldest to newest)
- `sort_alphabetically() -> List[TodoItem]`: Returns TodoItems sorted alphabetically by title

**Constraints**:
- IDs must remain unique across all operations
- Operations must maintain data integrity
- No persistence outside of application memory
- Backward compatibility with basic TodoItem operations maintained