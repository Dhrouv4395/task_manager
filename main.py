# import tkinter as tk
# from tkinter import ttk, messagebox
# from gui.add_task_tab import AddTaskTab
# from gui.view_tasks_tab import ViewTasksTab
# from gui.dashboard_tab import DashboardTab
# from utils.data_manager import DataManager

# class TaskManagerApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Task Manager Pro")
#         self.root.geometry("1400x800")
#         self.root.iconbitmap("assets/app1.ico")
        
#         self.data_manager = DataManager()
        
#         self.notebook = ttk.Notebook(root)
#         self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
#         self.add_task_tab = AddTaskTab(self.notebook, self.data_manager, self.refresh_all)
#         self.view_tasks_tab = ViewTasksTab(self.notebook, self.data_manager, self.load_task_for_edit)
#         self.dashboard_tab = DashboardTab(self.notebook, self.data_manager)
        
#         if len(self.data_manager.tasks) == 0:
#             self.prompt_initial_import()
    
#     def prompt_initial_import(self):
#         response = messagebox.askyesno(
#             "Import Existing Data",
#             "Would you like to import data from an existing Excel file?"
#         )
#         if response:
#             self.view_tasks_tab.import_from_excel()
    
#     def refresh_all(self):
#         self.view_tasks_tab.refresh_tree()
#         self.dashboard_tab.update_dashboard()
    
#     def load_task_for_edit(self, task):
#         self.add_task_tab.load_task(task)
#         self.notebook.select(0)

# def main():
#     root = tk.Tk()
#     app = TaskManagerApp(root)
#     root.mainloop()

# if __name__ == "__main__":
#     main()

# update with auto switch tab

import tkinter as tk
from tkinter import ttk, messagebox
from gui.add_task_tab import AddTaskTab
from gui.view_tasks_tab import ViewTasksTab
from gui.dashboard_tab import DashboardTab
from utils.data_manager import DataManager

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager Pro")
        self.root.geometry("1400x800")
        self.root.iconbitmap("assets/app1.ico")

        self.data_manager = DataManager()

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # TAB ORDER (IMPORTANT)
        # 0 → View Tasks
        # 1 → Add/Edit Task
        # 2 → Dashboard

        self.view_tasks_tab = ViewTasksTab(
            self.notebook,
            self.data_manager,
            self.load_task_for_edit
        )

        self.add_task_tab = AddTaskTab(
            self.notebook,
            self.data_manager,
            self.refresh_all
        )

        self.dashboard_tab = DashboardTab(
            self.notebook,
            self.data_manager
        )

        if len(self.data_manager.tasks) == 0:
            self.prompt_initial_import()

    def prompt_initial_import(self):
        response = messagebox.askyesno(
            "Import Existing Data",
            "Would you like to import data from an existing Excel file?"
        )
        if response:
            self.view_tasks_tab.import_from_excel()

    def refresh_all(self):
        self.view_tasks_tab.refresh_tree()
        self.dashboard_tab.update_dashboard()

    def load_task_for_edit(self, task):
        """Called when Edit button is clicked in View Tasks"""
        self.add_task_tab.load_task(task)
        self.notebook.select(1)   # ✅ Switch to Add/Edit Task

def main():
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
