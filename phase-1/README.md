# Todo Application - Phase 1 Implementation

This directory contains the implementation for Phase 1 of the Todo Application project: a unified in-memory, console-based Python todo app with all functionality levels.

## Features Implemented

### Basic Features
- Add new todo items with title and optional description
- View all existing todo items
- Update existing todo items (title, description, completion status)
- Delete todo items
- Input validation for all operations
- Console-based CLI interface

### Intermediate Features
- Priority levels (High, Medium, Low)
- Tags (Work, Home, Personal)
- Search by keyword
- Filter by status, priority, or tags
- Sort by priority, date, or alphabetically

## Running the Application

To run the unified console application with all features:

```bash
python src/cli/main.py
```

## Project Structure

```
src/
├── models/
│   └── todo_item.py         # Enhanced TodoItem model with priority and tags
├── services/
│   └── todo_service.py      # Business logic for todo operations with search/filter/sort
├── cli/
│   └── main.py              # Unified CLI interface with all functionality
└── lib/
    ├── validators.py        # Input validation utilities for all features
    └── errors.py            # Error handling infrastructure

tests/
├── unit/
│   ├── test_todo_item.py
│   ├── test_todo_service.py
│   └── test_validators.py
└── integration/
    └── test_cli_flow.py
```

## Architecture

The application follows a clear separation of concerns:
- **Models**: Represent the data structures (TodoItem with priority, tags, etc.)
- **Services**: Contain the business logic (TodoService with CRUD, search, filter, sort)
- **CLI**: Handle user interactions (main.py with menu system and commands)
- **Lib**: Contain utilities and infrastructure (validators, errors)

## Requirements

- Python 3.8 or higher
- No external dependencies (uses only Python standard library)