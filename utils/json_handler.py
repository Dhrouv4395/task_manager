import json
from tkinter import filedialog, messagebox
from datetime import datetime

class JSONHandler:
    def __init__(self, data_manager):
        self.data_manager = data_manager
    
    def import_from_json(self, refresh_callback):
        filename = filedialog.askopenfilename(
            title="Select JSON file to import",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'r') as f:
                imported_tasks = json.load(f)
            
            if not isinstance(imported_tasks, list):
                messagebox.showerror("Error", "Invalid JSON format")
                return
            
            for task in imported_tasks:
                task['_id'] = len(self.data_manager.tasks)
                task['_imported'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.data_manager.tasks.append(task)
            
            self.data_manager.save_data()
            refresh_callback()
            messagebox.showinfo("Success", f"Imported {len(imported_tasks)} tasks!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import JSON:\n{str(e)}")
    
    def export_to_json(self):
        if not self.data_manager.tasks:
            messagebox.showwarning("Warning", "No tasks to export!")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.data_manager.tasks, f, indent=2)
            messagebox.showinfo("Success", f"Exported {len(self.data_manager.tasks)} tasks!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export JSON:\n{str(e)}")