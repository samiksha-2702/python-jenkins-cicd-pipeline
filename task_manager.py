


def add_task(tasks, title):
    """Add a new task to the task list."""
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    return task


def complete_task(tasks, task_id):
    """Mark a task as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise ValueError("Task not found")


def get_tasks(tasks):
    """Return all tasks."""
    return tasks


def delete_task(tasks, task_id):
    """Delete a task using its ID."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return task

    raise ValueError("Task not found")
