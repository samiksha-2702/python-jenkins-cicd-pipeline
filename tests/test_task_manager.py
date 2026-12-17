import pytest

from task_manager import (
    add_task,
    complete_task,
    get_tasks,
    delete_task
)

def test_add_task():
    task = []

    task = add_task(task, "Learn Jenkins")

    assert task["id"] == 1
    assert task["title"] == "Learn Jenkins"
    assert task["completed"] is False

def test_add_task_empty_title():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "")

def test_complete_task():
    task = []

    add_task(task, "Learn Python")
    task = complete_task(task, 1)

    assert task["completed"] is True

def test_get_tasks():
    tasks = []

    add_task(tasks, "Learn Python")

    assert len(get_tasks(tasks)) == 1

def test_delete_task():
    tasks = []

    add_task(tasks, "Learn Python")
    delete_task(tasks, 1)

    assert len(tasks) == 0

def test_complete_nonexistent_task():
    tasks = []

    with pytest.raises(ValueError):
        complete_task(tasks, 1)