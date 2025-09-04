import json
import os

def load_tasks():
    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=2)

def add_task(tasks, task, priority, due_date):
    tasks.append({
        "task": task,
        "priority": priority,
        "due_date": due_date,
        "completed": False
    })
    save_tasks(tasks)

def mark_done(tasks, index):
    tasks[index]["completed"] = True
    save_tasks(tasks)

def delete_task(tasks, index):
    tasks.pop(index)
    save_tasks(tasks)
