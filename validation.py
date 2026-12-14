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