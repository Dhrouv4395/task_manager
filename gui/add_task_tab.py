# # gui/add_task_tab.py
# import tkinter as tk
# from tkinter import ttk, messagebox

# class AddTaskTab:
#     def __init__(self, notebook, data_manager, refresh_callback):
#         self.data_manager = data_manager
#         self.refresh_callback = refresh_callback
#         self.current_task = None
        
#         # Create main frame
#         self.frame = ttk.Frame(notebook)
#         notebook.add(self.frame, text="✏️ Add/Edit Task")
        
#         self.create_ui()
    
#     def create_ui(self):
#         """Create the UI elements"""
#         # Create canvas with scrollbar
#         canvas = tk.Canvas(self.frame)
#         scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=canvas.yview)
#         scrollable_frame = ttk.Frame(canvas)
        
#         scrollable_frame.bind(
#             "<Configure>",
#             lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
#         )
        
#         canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
#         canvas.configure(yscrollcommand=scrollbar.set)
        
#         # Input fields
#         fields_frame = ttk.LabelFrame(scrollable_frame, text="Task Details", padding=20)
#         fields_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
#         self.entries = {}
        
#         # Define fields
#         fields = [
#             ("Date", "entry"),
#             ("ISO", "entry"),
#             ("By", "entry"),
#             ("Varient's", "entry"),
#             ("Type", "combo", ["BIS-Certification", "High Rejection", "Map_Update", "Finetuning", 
#                                "MapConfig Update", "New Emission", "Review", "Emission Sepration", 
#                                "Adaptation", "Training", "Counterfeit", "Other"]),
#             ("of Deno/Emit", "entry"),
#             ("Status", "combo", ["PROGRESS", "Done", "Pending", "Review", "On Hold"]),
#             ("Iteration", "entry"),
#             ("Projects Details", "text"),
#             ("Dates", "entry"),
#             ("Hours", "entry"),
#             ("Network", "entry"),
#             ("Sub-Activity", "entry"),
#             ("Remarks", "entry"),
#             ("Article No.", "entry"),
#             ("Label No.", "entry"),
#             ("ADP_Version name", "entry")
#         ]
        
#         row = 0
#         for field_info in fields:
#             field_name = field_info[0]
#             field_type = field_info[1]
            
#             label = ttk.Label(fields_frame, text=field_name + ":")
#             label.grid(row=row, column=0, sticky='w', padx=5, pady=5)
            
#             if field_type == "entry":
#                 entry = ttk.Entry(fields_frame, width=50)
#                 entry.grid(row=row, column=1, padx=5, pady=5, sticky='ew')
#                 self.entries[field_name] = entry
#             elif field_type == "combo":
#                 combo = ttk.Combobox(fields_frame, values=field_info[2], width=48)
#                 combo.grid(row=row, column=1, padx=5, pady=5, sticky='ew')
#                 self.entries[field_name] = combo
#             elif field_type == "text":
#                 text = tk.Text(fields_frame, width=50, height=5)
#                 text.grid(row=row, column=1, padx=5, pady=5, sticky='ew')
#                 self.entries[field_name] = text
            
#             row += 1
        
#         fields_frame.columnconfigure(1, weight=1)
        
#         # Buttons
#         btn_frame = ttk.Frame(scrollable_frame)
#         btn_frame.pack(fill='x', padx=20, pady=10)
        
#         ttk.Button(btn_frame, text="➕ Add Task", command=self.add_task).pack(side='left', padx=5)
#         ttk.Button(btn_frame, text="🔄 Update Task", command=self.update_task).pack(side='left', padx=5)
#         ttk.Button(btn_frame, text="🗑️ Clear Fields", command=self.clear_fields).pack(side='left', padx=5)
        
#         canvas.pack(side="left", fill="both", expand=True)
#         scrollbar.pack(side="right", fill="y")
    
#     def get_task_data(self):
#         """Get task data from form fields"""
#         task = {}
#         for field_name, widget in self.entries.items():
#             if isinstance(widget, tk.Text):
#                 task[field_name] = widget.get('1.0', 'end-1c')
#             else:
#                 task[field_name] = widget.get()
#         return task
    
#     def add_task(self):
#         """Add new task"""
#         task = self.get_task_data()
#         self.data_manager.add_task(task)
#         self.refresh_callback()
#         messagebox.showinfo("Success", "Task added successfully!")
#         self.clear_fields()
    
#     def update_task(self):
#         """Update existing task"""
#         if not self.current_task:
#             messagebox.showwarning("Warning", "No task loaded for editing")
#             return
        
#         new_task = self.get_task_data()
#         if self.data_manager.update_task(self.current_task, new_task):
#             self.refresh_callback()
#             messagebox.showinfo("Success", "Task updated successfully!")
#             self.clear_fields()
#             self.current_task = None
#         else:
#             messagebox.showerror("Error", "Failed to update task")
    
#     def load_task(self, task):
#         """Load task data into form"""
#         self.current_task = task
#         self.clear_fields()
        
#         for field_name, widget in self.entries.items():
#             value = task.get(field_name, '')
#             if isinstance(widget, tk.Text):
#                 widget.insert('1.0', value)
#             else:
#                 widget.insert(0, value)
        
#         messagebox.showinfo("Info", "Task loaded. Modify and click 'Update Task'")
    
#     def clear_fields(self):
#         """Clear all input fields"""
#         for widget in self.entries.values():
#             if isinstance(widget, tk.Text):
#                 widget.delete('1.0', 'end')
#             else:
#                 widget.delete(0, 'end')
#         self.current_task = None



#---------------------------------------------------------new changes

import tkinter as tk
from tkinter import ttk, messagebox

class AddTaskTab:
    def __init__(self, notebook, data_manager, refresh_callback):
        self.data_manager = data_manager
        self.refresh_callback = refresh_callback
        self.current_task = None
        self.edit_mode = False  # Track if we're in edit mode
        
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="✏️ Add/Edit Task")
        self.create_ui()
    
    def create_ui(self):
        canvas = tk.Canvas(self.frame)
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Mode indicator
        self.mode_frame = ttk.Frame(scrollable_frame)
        self.mode_frame.pack(fill='x', padx=20, pady=(10, 0))
        self.mode_label = ttk.Label(self.mode_frame, text="Mode: Add New Task", 
                                     font=('Arial', 12, 'bold'), foreground='#4CAF50')
        self.mode_label.pack(side='left')
        
        fields_frame = ttk.LabelFrame(scrollable_frame, text="Task Details", padding=20)
        fields_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.entries = {}
        fields = [
            ("Date", "entry"),
            ("ISO", "entry"),
            ("By", "entry"),
            ("Varient's", "entry"),
            ("Type", "combo", ["BIS-Certification", "High Rejection", "Map_Update", "Finetuning", 
                               "MapConfig Update", "New Emission", "Review", "Emission Sepration", 
                               "Adaptation", "Training", "Counterfeit", "Other"]),
            ("of Deno/Emit", "entry"),
            ("Status", "combo", ["New", "provide Test Currency", "Adapt", "Test", "SAT Entry", "Finalize", "Closed", "On Hold", "Cancel"]),
            ("Iteration", "entry"),
            ("Projects Details", "text"),
            ("Dates", "entry"),
            ("Hours", "entry"),
            ("Network", "entry"),
            ("Sub-Activity", "entry"),
            ("Remarks", "entry"),
            ("Article No.", "entry"),
            ("Label No.", "entry"),
            ("ADP_Version name", "entry")
        ]
        
        for row, field_info in enumerate(fields):
            label = ttk.Label(fields_frame, text=field_info[0] + ":")
            label.grid(row=row, column=0, sticky='w', padx=5, pady=5)
            
            if field_info[1] == "entry":
                widget = ttk.Entry(fields_frame, width=50)
            elif field_info[1] == "combo":
                widget = ttk.Combobox(fields_frame, values=field_info[2], width=48)
            else:
                widget = tk.Text(fields_frame, width=50, height=5)
            
            widget.grid(row=row, column=1, padx=5, pady=5, sticky='ew')
            self.entries[field_info[0]] = widget
        
        fields_frame.columnconfigure(1, weight=1)
        
        btn_frame = ttk.Frame(scrollable_frame)
        btn_frame.pack(fill='x', padx=20, pady=10)
        
        self.add_btn = ttk.Button(btn_frame, text="➕ Add Task", command=self.add_task)
        self.add_btn.pack(side='left', padx=5)
        
        self.update_btn = ttk.Button(btn_frame, text="🔄 Update Task", command=self.update_task, state='disabled')
        self.update_btn.pack(side='left', padx=5)
        
        self.cancel_btn = ttk.Button(btn_frame, text="❌ Cancel Edit", command=self.cancel_edit, state='disabled')
        self.cancel_btn.pack(side='left', padx=5)
        
        ttk.Button(btn_frame, text="🗑️ Clear Fields", command=self.clear_fields).pack(side='left', padx=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def get_task_data(self):
        task = {}
        for field_name, widget in self.entries.items():
            if isinstance(widget, tk.Text):
                task[field_name] = widget.get('1.0', 'end-1c')
            else:
                task[field_name] = widget.get()
        return task
    
    def add_task(self):
        task = self.get_task_data()
        self.data_manager.add_task(task)
        self.refresh_callback()
        messagebox.showinfo("Success", "Task added successfully!")
        self.clear_fields()
    
    def update_task(self):
        if not self.current_task or not self.edit_mode:
            messagebox.showwarning("Warning", "No task loaded for editing.\n\nPlease:\n1. Go to 'View Tasks' tab\n2. Select a task\n3. Click 'Edit' button")
            return
        
        new_task = self.get_task_data()
        if self.data_manager.update_task(self.current_task, new_task):
            self.refresh_callback()
            messagebox.showinfo("Success", "Task updated successfully!")
            self.cancel_edit()  # Reset to add mode
        else:
            messagebox.showerror("Error", "Failed to update task")
    
    def load_task(self, task):
        """Load task for editing"""
        self.current_task = task
        self.edit_mode = True
        self.clear_fields()
        
        # Fill in the form
        for field_name, widget in self.entries.items():
            value = task.get(field_name, '')
            if isinstance(widget, tk.Text):
                widget.insert('1.0', value)
            else:
                widget.insert(0, value)
        
        # Update UI to show edit mode
        self.mode_label.config(text="Mode: Edit Task", foreground='#FF9800')
        self.add_btn.config(state='disabled')
        self.update_btn.config(state='normal')
        self.cancel_btn.config(state='normal')
        
        messagebox.showinfo("Edit Mode", "Task loaded for editing.\n\nModify the fields and click 'Update Task' to save changes.")
    
    def cancel_edit(self):
        """Cancel edit mode and return to add mode"""
        self.clear_fields()
        self.current_task = None
        self.edit_mode = False
        
        # Reset UI to add mode
        self.mode_label.config(text="Mode: Add New Task", foreground='#4CAF50')
        self.add_btn.config(state='normal')
        self.update_btn.config(state='disabled')
        self.cancel_btn.config(state='disabled')
    
    def clear_fields(self):
        """Clear all input fields"""
        for widget in self.entries.values():
            if isinstance(widget, tk.Text):
                widget.delete('1.0', 'end')
            else:
                widget.delete(0, 'end')
        
        # If not in edit mode, also reset the task reference
        if not self.edit_mode:
            self.current_task = None