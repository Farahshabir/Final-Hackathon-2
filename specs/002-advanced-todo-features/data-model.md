# Data Model: Advanced-Level Python Console Todo App

## Entities

### AdvancedTodoItem
Extends the basic TodoItem with recurrence and due date functionality as defined in the specification.

**Attributes**:
- `id` (int): Unique identifier for the todo item (auto-generated)
- `title` (str): Required title of the todo item (non-empty, max 100 characters)
- `description` (str): Optional description of the todo item (nullable, max 500 characters)
- `priority` (PriorityEnum): Priority level of the todo item (High, Medium, Low; default: Medium)
- `tags` (Set[TagEnum]): Set of tags/categories for the todo item (Work, Home, Personal; default: empty set)
- `is_completed` (bool): Flag indicating whether the todo is completed (default: False)
- `created_at` (datetime): Timestamp when the todo was created (auto-generated)
- `due_date` (datetime): Optional due date/time for the todo item (nullable)
- `recurrence_rule` (RecurrenceRule): Optional recurrence rule for recurring tasks (nullable)

**Validation Rules**:
- All validation rules from basic TodoItem apply
- If due_date is set, it must be a valid future date/time
- If recurrence_rule is set, it must be a valid RecurrenceRule object

**State Transitions**:
- New AdvancedTodoItem: `is_completed` = False, `due_date` = None, `recurrence_rule` = None
- Completed AdvancedTodoItem: `is_completed` = True (may trigger recurrence)
- Recurring AdvancedTodoItem: When completed, creates new instance based on recurrence_rule
- Deleted AdvancedTodoItem: Instance removed from storage

### RecurrenceRule
Defines how a task repeats according to the specification requirements.

**Attributes**:
- `frequency` (FrequencyEnum): How often the task repeats (DAILY, WEEKLY, MONTHLY)
- `interval` (int): Interval multiplier for the frequency (e.g., every 2 weeks would be WEEKLY with interval 2)
- `end_condition` (EndCondition): Defines when the recurrence ends (optional - could be after N occurrences or by a specific date)

**Validation Rules**:
- Frequency must be one of the valid enum values (DAILY, WEEKLY, MONTHLY)
- Interval must be a positive integer
- If end_condition is specified, it must be a valid EndCondition object

**State Transitions**:
- New RecurrenceRule: Created with specified frequency and interval
- Active RecurrenceRule: Used to generate new todo instances when parent is completed
- Expired RecurrenceRule: No longer generates new instances when end condition is met

### FrequencyEnum
Enumeration for recurrence frequencies.

**Values**:
- `DAILY`: Task repeats every day (or every N days if interval > 1)
- `WEEKLY`: Task repeats every week (or every N weeks if interval > 1)
- `MONTHLY`: Task repeats every month (or every N months if interval > 1)

### EndCondition
Defines when a recurring task stops repeating.

**Attributes**:
- `end_type` (EndTypeEnum): How the recurrence ends (BY_DATE or AFTER_OCCURRENCES)
- `end_value` (Union[datetime, int]): Either the end date or number of occurrences depending on end_type

**Validation Rules**:
- If end_type is BY_DATE, end_value must be a valid future datetime
- If end_type is AFTER_OCCURRENCES, end_value must be a positive integer

### Reminder
Notification settings for a task (future extension possibility).

**Attributes**:
- `task_id` (int): Reference to the AdvancedTodoItem
- `notify_time` (timedelta): Time offset before due date/time to trigger notification
- `is_active` (bool): Whether the reminder is currently active

**Validation Rules**:
- task_id must reference an existing AdvancedTodoItem
- notify_time must be a positive timedelta

## Relationships

### AdvancedTodoItem and RecurrenceRule
- One-to-zero-or-one relationship: Each AdvancedTodoItem may have zero or one RecurrenceRule
- When AdvancedTodoItem is completed and has a RecurrenceRule, a new AdvancedTodoItem is created following the rule

### AdvancedTodoItem and EndCondition
- An AdvancedTodoItem's RecurrenceRule may have an optional EndCondition that determines when recurrence stops

## Data Flow

### Creation Flow
1. User creates a new AdvancedTodoItem via CLI
2. If recurrence is specified, a RecurrenceRule is created and linked
3. If due date is specified, it's validated and stored
4. Item is stored in the in-memory collection

### Completion Flow
1. User marks an AdvancedTodoItem as completed
2. System checks if the item has a RecurrenceRule
3. If it does, and the rule hasn't reached its end condition:
   - A new AdvancedTodoItem is created with the same properties
   - The new item's due date is calculated based on the recurrence rule
   - The new item is added to the collection
4. Original item is marked as completed

### Retrieval Flow
1. System retrieves AdvancedTodoItem objects from in-memory collection
2. For display, calculates status (upcoming, overdue, completed) based on due_date and current time
3. Applies any necessary filtering or sorting as requested by the user

## Constraints

- All data remains in memory only (no persistence)
- IDs remain unique across all operations
- Operations maintain data integrity
- Backward compatibility with basic TodoItem operations maintained
- Recurrence rules follow calendar-based calculations (not fixed intervals)