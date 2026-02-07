# CLI Interface Contract: Advanced-Level Python Console Todo App

## Overview
This document describes the enhanced command-line interface contract for the Advanced-Level Console Todo Application. The application extends the basic functionality with recurrence rules, due dates, and reminder capabilities.

## Input/Output Patterns

### Input Format
- Menu selections: Single digit corresponding to menu option (e.g., "1", "2", "3")
- Text input: Freeform text within specified length limits
- ID input: Positive integers representing todo item IDs
- Priority selection: Single character (H for High, M for Medium, L for Low)
- Tag selection: Single character (W for Work, H for Home, P for Personal)
- Date input: YYYY-MM-DD format (e.g., "2026-12-31")
- Recurrence selection: Single character (D for Daily, W for Weekly, M for Monthly)

### Output Format
- Menu displays: Plain text with numbered options
- Todo listings: Formatted table with columns for ID, Status, Priority, Tags, Due Date, Title, Description
- Error messages: Prefixed with "Error:" followed by descriptive message
- Success messages: Brief confirmation of completed action
- Due date highlighting: Overdue tasks in red, upcoming in yellow, completed in green (simulated with text indicators)

## Operation Definitions

### 1. Add Recurring Todo with Due Date
**Input**:
- Title (required, 1-100 characters)
- Description (optional, 0-500 characters)
- Priority (H/M/L)
- Tags (W/H/P - multiple allowed)
- Due Date (optional, YYYY-MM-DD format)
- Recurrence Rule (D/W/M with optional interval)

**Output**:
- Success: Confirmation message with new todo ID and recurrence details
- Error: "Error: [specific validation error]"

### 2. View Todos with Status Indicators
**Input**: None

**Output**:
- Success: Formatted list of all todos with ID, Status, Priority, Tags, Due Date, and Title/Description
- Status indicators: [✓] for completed, [○] for pending, [⚠] for overdue
- Empty state: "No todos found."

### 3. Update Recurring Todo
**Input**:
- Todo ID (integer)
- Field to update (title, description, priority, tags, due date, recurrence rule, or completion status)
- New value (if updating title, description, priority, tags, due date, or recurrence rule)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found" or validation error

### 4. Delete Recurring Todo
**Input**: Todo ID (integer)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found"

## Advanced Feature Contracts

### 5. Recurring Task Management
**Input**: 
- Recurrence frequency (D/W/M)
- Optional interval (positive integer)
- Optional end condition (after N occurrences or by specific date)

**Output**:
- Success: Task created with recurrence rule applied
- When completed, new instance automatically created based on recurrence rule
- Error: "Error: Invalid recurrence parameters" or "Error: End condition must be in the future"

### 6. Due Date & Reminder Handling
**Input**: Date in YYYY-MM-DD format

**Output**:
- Success: Task created with due date
- During display: Tasks highlighted based on due date status (overdue, upcoming, completed)
- Error: "Error: Due date must be in the future" or "Error: Invalid date format, use YYYY-MM-DD"

### 7. Intelligent CLI Interaction
**Input**: User commands and selections

**Output**:
- Success: Helpful prompts, validation messages, and feedback
- Error: Clear error messages with suggestions for correction
- Validation: Real-time validation with helpful error messages

## Error Handling Contract

### Validation Errors
- Invalid input types will result in re-prompting
- Invalid values will result in error messages and re-prompting
- Empty required fields will result in error messages

### Business Logic Errors
- Attempting to update/delete non-existent todos will result in error messages
- Attempting to set due dates in the past will result in error messages
- Attempting to create invalid recurrence rules will result in error messages

## State Management Contract
- All data exists only in memory
- Data is lost when the application terminates
- IDs are maintained consistently within a single application session
- Recurring tasks automatically generate new instances when completed (until end condition is met)
- All basic and intermediate functionality remains unchanged and fully functional