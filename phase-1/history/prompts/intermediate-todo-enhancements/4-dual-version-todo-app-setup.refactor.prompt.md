---
id: 4
title: "Dual Version Todo App Setup"
stage: refactor
date_iso: "2026-02-07"
surface: "agent"
model: "Qwen"
feature: "intermediate-todo-enhancements"
branch: "001-intermediate-todo-enhancements"
user: "user"
command: "/sp.refactor"
labels: ["refactor", "todo-app", "dual-version", "structure"]
links:
  spec: "specs/001-intermediate-todo-enhancements/spec.md"
  plan: "specs/001-intermediate-todo-enhancements/plan.md"
  tasks: "specs/001-intermediate-todo-enhancements/tasks.md"
  ticket: null
  adr: null
  pr: null
files:
  - "src/basic/main.py"
  - "src/intermediate/main.py"
  - "README.md"
tests:
  - "tests/unit/test_todo_item.py"
  - "tests/unit/test_todo_service.py"
  - "tests/integration/test_cli_flow.py"
outcome: "Successfully created dual versions of the todo app with separate interfaces"
evaluation: "Both basic and intermediate versions are working correctly with appropriate features exposed"
---

# Prompt History Record

## PROMPT_TEXT

User requested to set up separate main.py files for basic and intermediate versions of the todo app so they can run independently.

## Response

I implemented Approach 1 (Separate Directories) as requested by the user:

1. Created separate directories for basic and intermediate versions:
   - `src/basic/main.py` - Basic version with core CRUD functionality
   - `src/intermediate/main.py` - Enhanced version with priorities, tags, search, filter, sort

2. Each version has its own CLI interface tailored to its feature set:
   - Basic version: Simple menu with add, view, update, delete, exit
   - Intermediate version: Enhanced menu with all additional features

3. Both versions share the same underlying components:
   - TodoItem model (with all properties available)
   - TodoService (with all methods available)
   - Validation utilities
   - Error handling infrastructure

4. Updated the README to explain how to run both versions

The implementation allows users to run either version independently:
- `python src/basic/main.py` - for the basic version
- `python src/intermediate/main.py` - for the enhanced version

Both versions were tested and confirmed to be working correctly, and all existing tests continue to pass.

## Files Created/Modified

- `src/basic/main.py` - Basic version CLI interface
- `src/intermediate/main.py` - Enhanced version CLI interface
- `README.md` - Updated with instructions for both versions