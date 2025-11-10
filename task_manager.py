# Minor edit
# Minor edit
import json
import os
from utils import is_valid_date

TASK_FILE = "tasks.json"

class TaskManager:
    def __init__(self):
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if not os.path.exists(TASK_FILE):
            return []

        with open(TASK_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def save_tasks(self):
        with open(TASK_FILE, "w") as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, title, description="", due_date="", priority="medium"):
        if due_date and not is_valid_date(due_date):
             raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "due_date": due_date,
            "priority": priority,
            "completed": False,
        }
        self.tasks.append(task)
        self.save_tasks()

    def list_tasks(self, priority=None, due_date=None):
        filtered_tasks = self.tasks[:] # Create a copy to avoid modifying the original
        if priority:
            filtered_tasks = [task for task in filtered_tasks if task["priority"].lower() == priority.lower()]
        if due_date:
            filtered_tasks = [task for task in filtered_tasks if task["due_date"] == due_date]

        return filtered_tasks

    def complete_task(self, task_id):
        task = self.get_task(task_id)
        if task:
            task["completed"] = True
            self.save_tasks()
        else:
            raise ValueError(f"Task with ID {task_id} not found.")

    def edit_task(self, task_id, title, description, due_date, priority):
        task = self.get_task(task_id)
        if task:
            if due_date and not is_valid_date(due_date):
                 raise ValueError("Invalid date format. Please use YYYY-MM-DD.")
            task["title"] = title
            task["description"] = description
            task["due_date"] = due_date
            task["priority"] = priority
            self.save_tasks()
        else:
            raise ValueError(f"Task with ID {task_id} not found.")


    def get_task(self, task_id):
         try:
            task_id = int(task_id)
         except ValueError:
            raise ValueError("Task ID must be an integer")
         for task in self.tasks:
            if task["id"] == task_id:
                return task
         return None