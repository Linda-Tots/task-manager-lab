from task_utils import add_task, mark_task_complete, view_pending_tasks, calculate_progress
from validation import validate_task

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
                if index == 0:
                    real_index = 0
                else:
                    real_index = index - 1
                task_to_complete = pending[real_index]
                real_task_index = tasks.index(task_to_complete)
                if mark_task_complete(tasks, real_task_index):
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