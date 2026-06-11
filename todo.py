# Import Path so we can work with file and folder paths in a clean way.
from pathlib import Path

# Create a path object that points to test.txt in the same folder as this script.
filename = Path(__file__).with_name("test.txt")

# Create test.txt if it does not exist yet. If it already exists, do nothing.
filename.touch(exist_ok=True)

while True:
    print("Welcome to the Task Manager!")
    print("1. Add Task\n2. Remove Task\n3. All Tasks\n4. Exit")
    task = input("Please enter option: (1-4) ")



    # Add a new task.
    if task == '1':
        # Get task text and remove extra spaces from both ends.
        new_task = input("Enter Task: ").strip()

        # Only save the task if the user typed something.
        if new_task:
            # Open file in append mode so new tasks are added at the bottom.
            with open(filename, 'a', encoding='utf-8') as file:
                # Write the task followed by a new line.
                file.write(new_task + "\n")
            print("Task added.")
        else:
            print("Task cannot be empty.")



    # Remove an existing task by number.
    elif task == '2':
        # Read all non-empty lines and store them as a list of tasks.
        with open(filename, 'r', encoding='utf-8') as file:
            tasks = [line.strip() for line in file.readlines() if line.strip()]

        # If there are no tasks, nothing can be removed.
        if not tasks:
            print("No tasks to remove.")
            continue

        # Show tasks with numbers so the user can choose one.
        print("Tasks:")
        for i, item in enumerate(tasks, start=1):
            print(f"{i}. {item}")

        selection = input("Enter task number to remove: ").strip()

        # Validate that the input is a number.
        if not selection.isdigit():
            print("Please enter a valid number.")
            continue

        # Convert user number to list index (list starts at 0, user sees 1).
        index = int(selection) - 1

        # Check that the chosen number is inside the valid range.
        if index < 0 or index >= len(tasks):
            print("Task number out of range.")
            continue

        # Remove the selected task from the list.
        removed = tasks.pop(index)

        # Rewrite the entire file with the remaining tasks.
        with open(filename, 'w', encoding='utf-8') as file:
            if tasks:
                file.write("\n".join(tasks) + "\n")

        # Confirm which task was removed.
        print(f"Removed: {removed}")



    # Show all tasks.
    elif task == '3':
        # Read all non-empty lines and store them as tasks.
        with open(filename, 'r', encoding='utf-8') as file:
            tasks = [line.strip() for line in file.readlines() if line.strip()]

        if not tasks:
            print("No tasks yet.")
        else:
            # Print tasks with numbers.
            for i, item in enumerate(tasks, start=1):
                print(f"{i}. {item}")



    # Exit the program loop.
    elif task == '4':
        print("Exiting Program...")
        break

    # Handle any menu choice other than 1, 2, 3, or 4.
    else:
        print("Invalid option. Please enter 1-4.")