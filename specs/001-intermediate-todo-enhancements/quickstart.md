# Quickstart Guide: Intermediate-Level Python Console Todo App

## Running the Application

1. Ensure you have Python 3.8+ installed on your system
2. Navigate to the project root directory
3. Run the application with the following command:
   ```
   python src/cli/main.py
   ```

## Using the Enhanced Application

Once the application starts, you'll see an enhanced menu with the following options:

```
Todo Application Menu:
1. Add a new todo (with priority and tags)
2. View all todos
3. Update a todo (including priority and tags)
4. Delete a todo
5. Search todos by keyword
6. Filter todos (by status, priority, or tags)
7. Sort todos (by priority, date, or alphabetically)
8. Exit
Choose an option (1-8):
```

### Adding a Todo with Priority and Tags
1. Select option `1` from the menu
2. Enter the title for your todo (required, max 100 characters)
3. Optionally enter a description (max 500 characters)
4. Select a priority level: High, Medium, or Low
5. Add tags by selecting from: Work, Home, Personal (multiple allowed)
6. The todo will be added to your list with all attributes

### Searching Todos
1. Select option `5` from the menu
2. Enter a keyword to search for in titles and descriptions
3. All matching todos will be displayed

### Filtering Todos
1. Select option `6` from the menu
2. Choose a filter type:
   - Status (completed/incomplete)
   - Priority (High/Medium/Low)
   - Tags (Work/Home/Personal)
3. The filtered list will be displayed

### Sorting Todos
1. Select option `7` from the menu
2. Choose a sorting criterion:
   - By priority (High to Low)
   - By creation date (oldest to newest)
   - Alphabetically by title
3. The sorted list will be displayed

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Each todo has a unique ID assigned automatically
- Titles are required and must be between 1 and 100 characters
- Descriptions are optional and can be up to 500 characters
- Priority levels are High, Medium, or Low
- Tags can be Work, Home, or Personal (multiple tags allowed)
- The application validates all inputs and will prompt you again if invalid data is entered
- All existing basic functionality (CRUD operations) remains unchanged and fully functional