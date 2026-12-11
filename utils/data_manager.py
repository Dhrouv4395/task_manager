# utils/data_manager.py
import json
import os
from datetime import datetime

class DataManager:
    def __init__(self, data_file="tasks_data.json"):
        self.data_file = data_file
        self.tasks = []
        self.load_data()
    
    def load_data(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []
    
    def save_data(self):
        """Save tasks to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def add_task(self, task):
        """Add new task"""
        task['_id'] = len(self.tasks)
        task['_created'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.tasks.append(task)
        self.save_data()
    
    def update_task(self, old_task, new_task):
        """Update existing task"""
        for i, task in enumerate(self.tasks):
            if task == old_task:
                new_task['_modified'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                new_task['_id'] = task.get('_id')
                new_task['_created'] = task.get('_created')
                self.tasks[i] = new_task
                self.save_data()
                return True
        return False
    
    def delete_task(self, task):
        """Delete task"""
        if task in self.tasks:
            self.tasks.remove(task)
            self.save_data()
            return True
        return False
    
    def get_all_tasks(self):
        """Get all tasks"""
        return self.tasks