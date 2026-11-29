import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    file = open(FILE_NAME, "r")
    tasks = json.load(file)
    file.close()
    return tasks


def save_tasks(tasks):
    file = open(FILE_NAME, "w")
    json.dump(tasks, file, indent=2)
    file.close()


def add_task(description):
    tasks = load_tasks()

   
    if len(tasks) == 0:
        new_id = 1
    else:
        last_task = tasks[-1]
        new_id = last_task["id"] + 1

    now = str(datetime.now())[:19]

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully! ID:", new_id)


args = sys.argv

if len(args) == 3 and args[1] == "add":
    task_name = args[2]
    add_task(task_name)
else:
    print('Usage: python3 task_cli.py add "Task name"')