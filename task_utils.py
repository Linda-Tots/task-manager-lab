from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

tasks = []

def add_task(title, description, due_date):
    if not validate_task_title(title):
        return
    if not validate_task_description(description):
        return
    if not validate_due_date(due_date):
        return
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print(f"Task '{title}' added successfully.")

def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print(f"Task '{tasks[index]['title']}' marked as complete.")
    else:
        print("Error: Invalid task index.")

def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
    else:
        print("Pending Tasks:")
        for index, task in enumerate(tasks):
            if not task["completed"]:
                print(f"{index}. {task['title']}: {task['description']} (Due: {task['due_date']})")
    return pending_tasks

def calculate_progress(tasks=tasks):
    total_tasks = len(tasks)
    if total_tasks == 0:
        print("No tasks available.")
        return 0
    completed_tasks = sum(1 for task in tasks if task["completed"])
    progress = (completed_tasks / total_tasks) * 100
    print(f"Progress: {completed_tasks}/{total_tasks} tasks completed ({progress:.2f}%)")
    return progress