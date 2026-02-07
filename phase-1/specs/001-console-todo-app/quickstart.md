# Quickstart Guide: Console Todo Application

## Running the Application

1. Ensure you have Python 3.8+ installed on your system
2. Navigate to the project root directory
3. Run the application with the following command:
   ```
   python src/cli/main.py
   ```

## Using the Application

Once the application starts, you'll see a menu with the following options:

```
Todo Application Menu:
1. Add a new todo
2. View all todos
3. Update a todo
4. Delete a to
5. Exit
Choose an option (1-5):
```

### Adding a Todo
1. Select option `1` from the menu
2. Enter the title for your todo (required, max 100 characters)
3. Optionally enter a description (max 500 characters)
4. The todo will be added to your list

### Viewing Todos
1. Select option `2` from the menu
2. All todos will be displayed with their ID, title, description, and completion status
3. Completed todos will be marked with a [✓] symbol

### Updating a Todo
1. Select option `3` from the menu
2. Enter the ID of the todo you wish to update
3. Choose which property to update:
   - Title
   - Description
   - Completion status
4. Enter the new value when prompted

### Deleting a Todo
1. Select option `4` from the menu
2. Enter the ID of the todo you wish to delete
3. Confirm the deletion when prompted

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Each todo has a unique ID assigned automatically
- Titles are required and must be between 1 and 100 characters
- Descriptions are optional and can be up to 500 characters
- The application validates all inputs and will prompt you again if invalid data is entered