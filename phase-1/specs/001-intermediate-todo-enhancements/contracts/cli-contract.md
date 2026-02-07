# CLI Interface Contract: Intermediate-Level Python Console Todo App

## Overview
This document describes the enhanced command-line interface contract for the Intermediate-Level Console Todo Application. The application extends the basic functionality with priority levels, tags, search, filter, and sort capabilities.

## Input/Output Patterns

### Input Format
- Menu selections: Single digit corresponding to menu option (e.g., "1", "2", "3")
- Text input: Freeform text within specified length limits
- ID input: Positive integers representing todo item IDs
- Priority selection: Single character (H for High, M for Medium, L for Low)
- Tag selection: Single character (W for Work, H for Home, P for Personal)

### Output Format
- Menu displays: Plain text with numbered options
- Todo listings: Formatted table with columns for ID, Status, Priority, Tags, Title, Description
- Error messages: Prefixed with "Error:" followed by descriptive message
- Success messages: Brief confirmation of completed action

## Operation Definitions

### 1. Add Todo with Priority and Tags
**Input**: 
- Title (required, 1-100 characters)
- Description (optional, 0-500 characters)
- Priority (H/M/L)
- Tags (W/H/P - multiple allowed)

**Output**:
- Success: Confirmation message with new todo ID
- Error: "Error: Title is required and cannot be empty" or "Error: Invalid priority/tag value"

### 2. View Todos
**Input**: None

**Output**:
- Success: Formatted list of all todos with ID, Status, Priority, Tags, Title, and Description
- Empty state: "No todos found."

### 3. Update Todo
**Input**:
- Todo ID (integer)
- Field to update (title, description, priority, tags, or completion status)
- New value (if updating title, description, priority, or tags)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found" or validation error

### 4. Delete Todo
**Input**: Todo ID (integer)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found"

### 5. Search Todos
**Input**: Keyword to search for

**Output**:
- Success: Formatted list of matching todos
- No matches: "No todos match your search query."

### 6. Filter Todos
**Input**: Filter criteria (status, priority, or tags)

**Output**:
- Success: Formatted list of filtered todos
- No matches: "No todos match your filter criteria."

### 7. Sort Todos
**Input**: Sort criteria (priority, date, or alphabetical)

**Output**:
- Success: Formatted list of todos in sorted order

## Error Handling Contract

### Validation Errors
- Invalid input types will result in re-prompting
- Invalid values will result in error messages and re-prompting
- Empty required fields will result in error messages

### Business Logic Errors
- Attempting to update/delete non-existent todos will result in error messages
- Attempting to use invalid priority or tag values will result in error messages

## State Management Contract
- All data exists only in memory
- Data is lost when the application terminates
- IDs are maintained consistently within a single application session
- All basic functionality from the beginner level remains unchanged