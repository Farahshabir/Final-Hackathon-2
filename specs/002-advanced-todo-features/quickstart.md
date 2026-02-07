# Quickstart Guide: Advanced-Level Python Console Todo App

## Running the Application

1. Ensure you have Python 3.8+ installed on your system
2. Navigate to the project root directory
3. Run the application with the following command:
   ```bash
   python src/cli/main.py
   ```

## Using the Enhanced Application

Once the application starts, you'll see an enhanced menu with the following options:

```
Enhanced Todo Application Menu:
1. Add a new todo (with priority, tags, due date, recurrence)
2. View all todos
3. Update a todo (including priority, tags, due date, recurrence)
4. Delete a todo
5. Exit
Choose an option (1-5):
```

### Adding a Recurring Todo
1. Select option `1` from the menu
2. Enter the title for your todo (required, max 100 characters)
3. Optionally enter a description (max 500 characters)
4. Select a priority level: High, Medium, or Low
5. Add tags by selecting from: Work, Home, Personal (multiple allowed)
6. Optionally set a due date in YYYY-MM-DD format
7. Optionally configure recurrence: Daily, Weekly, or Monthly
8. The recurring todo will be added and will automatically reschedule when completed

### Setting Due Dates and Reminders
1. When adding or updating a todo, you can set a due date
2. The system will highlight upcoming and overdue tasks when viewing the list
3. Due dates help with prioritizing tasks based on deadlines

### Managing Recurring Tasks
1. When adding a task, select the recurrence option
2. Choose frequency: Daily, Weekly, or Monthly
3. When you complete a recurring task, a new instance will be automatically created based on the recurrence rule
4. You can pause, modify, or cancel recurring tasks as needed

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Each todo has a unique ID assigned automatically
- Titles are required and must be between 1 and 100 characters
- Descriptions are optional and can be up to 500 characters
- Priority levels are High, Medium, or Low
- Tags can be Work, Home, or Personal (multiple tags allowed)
- Due dates must be in the future
- Recurring tasks automatically generate new instances when completed (until end condition is met)
- The application validates all inputs and will prompt you again if invalid data is entered
- All existing functionality from basic and intermediate levels remains fully functional