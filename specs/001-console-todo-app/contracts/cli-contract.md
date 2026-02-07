# CLI Interface Contract: Console Todo Application

## Overview
This document describes the command-line interface contract for the Console Todo Application. Since this is a console application without a traditional API, the contract defines the user interactions, input/output formats, and error handling behavior.

## Input/Output Patterns

### Input Format
- Menu selections: Single digit corresponding to menu option (e.g., "1", "2", "3")
- Text input: Freeform text within specified length limits
- ID input: Positive integers representing todo item IDs

### Output Format
- Menu displays: Plain text with numbered options
- Todo listings: Formatted table with columns for ID, Title, Description, and Status
- Error messages: Prefixed with "Error:" followed by descriptive message
- Success messages: Brief confirmation of completed action

## Operation Definitions

### 1. Add Todo
**Input**: 
- Title (required, 1-100 characters)
- Description (optional, 0-500 characters)

**Output**:
- Success: Confirmation message with new todo ID
- Error: "Error: Title is required and cannot be empty" or "Error: Title exceeds 100 characters"

### 2. View Todos
**Input**: None

**Output**:
- Success: Formatted list of all todos with ID, Title, Description, and Status
- Empty state: "No todos found."

### 3. Update Todo
**Input**:
- Todo ID (integer)
- Field to update (title, description, or completion status)
- New value (if updating title or description)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found" or validation error

### 4. Delete Todo
**Input**: Todo ID (integer)

**Output**:
- Success: Confirmation message
- Error: "Error: Todo with ID [X] not found"

## Error Handling Contract

### Validation Errors
- Invalid input types will result in re-prompting
- Invalid values will result in error messages and re-prompting
- Empty required fields will result in error messages

### Business Logic Errors
- Attempting to update/delete non-existent todos will result in error messages
- Attempting to mark already completed todos as completed will succeed silently

## State Management Contract
- All data exists only in memory
- Data is lost when the application terminates
- IDs are maintained consistently within a single application session