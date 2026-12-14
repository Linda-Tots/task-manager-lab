def add_task(tasks, title, description, due_date):
    task = {
        'title': title,
        'description': description,
        'due_date': due_date,
        'completed': False
    }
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