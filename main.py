from datetime import datetime

def validate_task(title, description, due_date):
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    if len(due_date.strip()) == 0:
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    return True

def add_task(tasks, title, description, due_date):
    task = {'title': title, 'description': description, 'due_date': due_date, 'completed': False}
    tasks.append(task)
    return task

def mark_task_complete(tasks, index):
    if 0 <= index < len(tasks):
        tasks[index]['completed'] = True
        return True
    return False

def view_pending_tasks(tasks):
    pending = [task for task in tasks if not task['completed']]
    if len(pending) == 0:
        print("No pending tasks.")
    else:
        print("Pending Tasks:")
        for i, task in enumerate(pending, start=1):
            print(f"{i}. {task['title']}: {task['description']} (Due: {task['due_date']})")
    return pending

def calculate_progress(tasks):
    if len(tasks) == 0:
        return 0.0
    completed = sum(1 for task in tasks if task['completed'])
    return (completed / len(tasks)) * 100

def main():
    tasks = []
    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                validate_task(title, description, due_date)
                add_task(tasks, title, description, due_date)
                print("Task added successfully!")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            pending = view_pending_tasks(tasks)
            if len(pending) == 0:
                continue
            try:
                index = int(input("Enter the index of the task to mark as complete: "))
                real_index = 0 if index == 0 else index - 1
                task_to_complete = pending[real_index]
                if mark_task_complete(tasks, tasks.index(task_to_complete)):
                    print("Task marked as complete!")
                else:
                    print("Error: Invalid index.")
            except (ValueError, IndexError):
                print("Error: Invalid index.")
        elif choice == "3":
            view_pending_tasks(tasks)
        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Progress: {progress:.2f}%")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()