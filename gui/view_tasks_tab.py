# # gui/view_tasks_tab.py
# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog
# from utils.excel_handler import ExcelHandler
# from utils.json_handler import JSONHandler

# class ViewTasksTab:
#     def __init__(self, notebook, data_manager, load_callback):
#         self.data_manager = data_manager
#         self.load_callback = load_callback
#         self.excel_handler = ExcelHandler(data_manager)
#         self.json_handler = JSONHandler(data_manager)
        
#         # Create main frame
#         self.frame = ttk.Frame(notebook)
#         notebook.add(self.frame, text="📋 View Tasks")
        
#         self.create_ui()
#         self.refresh_tree()
    
#     def create_ui(self):
#         """Create the UI elements"""
#         # Top controls
#         controls_frame = ttk.Frame(self.frame)
#         controls_frame.pack(fill='x', padx=10, pady=5)
        
#         # Search
#         search_frame = ttk.Frame(controls_frame)
#         search_frame.pack(side='left', fill='x', expand=True)
        
#         ttk.Label(search_frame, text="🔍 Search:").pack(side='left', padx=5)
#         self.search_var = tk.StringVar()
#         self.search_var.trace('w', self.filter_tasks)
#         ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side='left', padx=5)
        
#         # Import/Export buttons
#         io_frame = ttk.Frame(controls_frame)
#         io_frame.pack(side='right')
        
#         ttk.Button(io_frame, text="⬇️  Excel", command=self.import_from_excel).pack(side='left', padx=2)
#         ttk.Button(io_frame, text="⬇️  JSON", command=self.import_from_json).pack(side='left', padx=2)
#         ttk.Button(io_frame, text="⬆️  Excel", command=self.export_to_excel).pack(side='left', padx=2)
#         ttk.Button(io_frame, text="⬆️  JSON", command=self.export_to_json).pack(side='left', padx=2)
        
#         # Treeview container with BOTH scrollbars
#         tree_container = ttk.Frame(self.frame)
#         tree_container.pack(fill='both', expand=True, padx=10, pady=5)
        
#         # Style configuration
#         style = ttk.Style()
#         style.configure("Treeview",
#                        background="#ffffff",
#                        foreground="#000000",
#                        rowheight=30,
#                        fieldbackground="#ffffff",
#                        font=('Arial', 10))
#         style.map('Treeview', background=[('selected', '#0078d7')])
#         style.configure("Treeview.Heading",
#                        font=('Arial', 11, 'bold'),
#                        background="#4CAF50",
#                        foreground="Black")
        
#         # Scrollbars
#         vsb = ttk.Scrollbar(tree_container, orient="vertical")
#         hsb = ttk.Scrollbar(tree_container, orient="horizontal")
        
#         # Treeview with all columns
#         columns = ["Date", "ISO", "By", "Varient's", "Type", "of Deno/Emit", 
#                    "Status", "Iteration", "Projects Details", "Dates", "Hours",
#                    "Network", "Sub-Activity", "Remarks", "Article No.", 
#                    "Label No.", "ADP_Version name"]
        
#         self.tree = ttk.Treeview(tree_container, columns=columns, show='tree headings', 
#                                  yscrollcommand=vsb.set, xscrollcommand=hsb.set, height=20)
        
#         vsb.config(command=self.tree.yview)
#         hsb.config(command=self.tree.xview)
        
#         # Column configuration
#         column_widths = {
#             "Date": 110, "ISO": 60, "By": 100, "Varient's": 150, "Type": 130,
#             "of Deno/Emit": 100, "Status": 100, "Iteration": 80, "Projects Details": 250,
#             "Dates": 100, "Hours": 70, "Network": 100, "Sub-Activity": 150,
#             "Remarks": 200, "Article No.": 110, "Label No.": 110, "ADP_Version name": 150
#         }
        
#         self.tree.column("#0", width=40, minwidth=40, stretch=False)
#         self.tree.heading("#0", text="№")
        
#         for col in columns:
#             self.tree.heading(col, text=col, anchor='w')
#             self.tree.column(col, width=column_widths.get(col, 100), minwidth=80, anchor='w')
        
#         # Grid layout for scrollbars
#         self.tree.grid(row=0, column=0, sticky='nsew')
#         vsb.grid(row=0, column=1, sticky='ns')
#         hsb.grid(row=1, column=0, sticky='ew')
        
#         tree_container.grid_rowconfigure(0, weight=1)
#         tree_container.grid_columnconfigure(0, weight=1)
        
#         # Alternating row colors
#         self.tree.tag_configure('oddrow', background='#f9f9f9')
#         self.tree.tag_configure('evenrow', background='#ffffff')
        
#         # Action buttons
#         btn_frame = ttk.Frame(self.frame)
#         btn_frame.pack(fill='x', padx=10, pady=5)
        
#         ttk.Button(btn_frame, text="✏️ Edit", command=self.load_for_edit).pack(side='left', padx=5)
#         ttk.Button(btn_frame, text="🗑️ Delete", command=self.delete_task).pack(side='left', padx=5)
#         ttk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_tree).pack(side='left', padx=5)
        
#         self.status_label = ttk.Label(btn_frame, text="", font=('Arial', 10, 'bold'))
#         self.status_label.pack(side='right', padx=5)
    
#     def refresh_tree(self):
#         """Refresh treeview with current tasks"""
#         for item in self.tree.get_children():
#             self.tree.delete(item)
        
#         tasks = self.data_manager.get_all_tasks()
#         for idx, task in enumerate(tasks):
#             values = [
#                 task.get('Date', ''),
#                 task.get('ISO', ''),
#                 task.get('By', ''),
#                 task.get("Varient's", ''),
#                 task.get('Type', ''),
#                 task.get('of Deno/Emit', ''),
#                 task.get('Status', ''),
#                 task.get('Iteration', ''),
#                 task.get('Projects Details', '')[:50] + '...' if len(task.get('Projects Details', '')) > 50 else task.get('Projects Details', ''),
#                 task.get('Dates', ''),
#                 task.get('Hours', ''),
#                 task.get('Network', ''),
#                 task.get('Sub-Activity', ''),
#                 task.get('Remarks', ''),
#                 task.get('Article No.', ''),
#                 task.get('Label No.', ''),
#                 task.get('ADP_Version name', '')
#             ]
#             tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
#             self.tree.insert('', 'end', text=str(idx+1), values=values, tags=(tag,))
        
#         self.status_label.config(text=f"Total Tasks: {len(tasks)}")
    
#     def filter_tasks(self, *args):
#         """Filter tasks based on search"""
#         search_term = self.search_var.get().lower()
        
#         for item in self.tree.get_children():
#             self.tree.delete(item)
        
#         tasks = self.data_manager.get_all_tasks()
#         filtered_count = 0
        
#         for idx, task in enumerate(tasks):
#             task_str = ' '.join(str(v).lower() for v in task.values())
#             if search_term in task_str:
#                 values = [
#                     task.get('Date', ''),
#                     task.get('ISO', ''),
#                     task.get('By', ''),
#                     task.get("Varient's", ''),
#                     task.get('Type', ''),
#                     task.get('of Deno/Emit', ''),
#                     task.get('Status', ''),
#                     task.get('Iteration', ''),
#                     task.get('Projects Details', '')[:50] + '...' if len(task.get('Projects Details', '')) > 50 else task.get('Projects Details', ''),
#                     task.get('Dates', ''),
#                     task.get('Hours', ''),
#                     task.get('Network', ''),
#                     task.get('Sub-Activity', ''),
#                     task.get('Remarks', ''),
#                     task.get('Article No.', ''),
#                     task.get('Label No.', ''),
#                     task.get('ADP_Version name', '')
#                 ]
#                 tag = 'evenrow' if filtered_count % 2 == 0 else 'oddrow'
#                 self.tree.insert('', 'end', text=str(filtered_count+1), values=values, tags=(tag,))
#                 filtered_count += 1
        
#         if search_term:
#             self.status_label.config(text=f"Showing {filtered_count} of {len(tasks)} tasks")
#         else:
#             self.status_label.config(text=f"Total Tasks: {len(tasks)}")
    
#     def load_for_edit(self):
#         """Load selected task for editing"""
#         selected = self.tree.selection()
#         if not selected:
#             messagebox.showwarning("Warning", "Please select a task to edit")
#             return
        
#         item = self.tree.item(selected[0])
#         row_num = int(item['text']) - 1
        
#         tasks = self.data_manager.get_all_tasks()
#         if 0 <= row_num < len(tasks):
#             self.load_callback(tasks[row_num])
    
#     def delete_task(self):
#         """Delete selected task"""
#         selected = self.tree.selection()
#         if not selected:
#             messagebox.showwarning("Warning", "Please select a task to delete")
#             return
        
#         if messagebox.askyesno("Confirm", "Delete this task?"):
#             item = self.tree.item(selected[0])
#             row_num = int(item['text']) - 1
            
#             tasks = self.data_manager.get_all_tasks()
#             if 0 <= row_num < len(tasks):
#                 self.data_manager.delete_task(tasks[row_num])
#                 self.refresh_tree()
#                 messagebox.showinfo("Success", "Task deleted!")
    
#     def import_from_excel(self):
#         self.excel_handler.import_from_excel(self.refresh_tree)
    
#     def export_to_excel(self):
#         self.excel_handler.export_to_excel()
    
#     def import_from_json(self):
#         self.json_handler.import_from_json(self.refresh_tree)
    
#     def export_to_json(self):
#         self.json_handler.export_to_json()



# gui/view_tasks_tab.py with color coded
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from utils.excel_handler import ExcelHandler
from utils.json_handler import JSONHandler

class ViewTasksTab:
    def __init__(self, notebook, data_manager, load_callback):
        self.data_manager = data_manager
        self.load_callback = load_callback
        self.excel_handler = ExcelHandler(data_manager)
        self.json_handler = JSONHandler(data_manager)

        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="📋 View Tasks")

        self.create_ui()
        self.refresh_tree()

    def create_ui(self):
        # ---------------- Top Controls ----------------
        controls_frame = ttk.Frame(self.frame)
        controls_frame.pack(fill='x', padx=10, pady=5)

        search_frame = ttk.Frame(controls_frame)
        search_frame.pack(side='left', fill='x', expand=True)

        ttk.Label(search_frame, text="🔍 Search:").pack(side='left', padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_tasks)
        ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side='left', padx=5)

        io_frame = ttk.Frame(controls_frame)
        io_frame.pack(side='right')

        ttk.Button(io_frame, text="⬇️ Excel", command=self.import_from_excel).pack(side='left', padx=2)
        ttk.Button(io_frame, text="⬇️ JSON", command=self.import_from_json).pack(side='left', padx=2)
        ttk.Button(io_frame, text="⬆️ Excel", command=self.export_to_excel).pack(side='left', padx=2)
        ttk.Button(io_frame, text="⬆️ JSON", command=self.export_to_json).pack(side='left', padx=2)

        # ---------------- Treeview ----------------
        tree_container = ttk.Frame(self.frame)
        tree_container.pack(fill='both', expand=True, padx=10, pady=5)

        style = ttk.Style()
        style.configure("Treeview", rowheight=30, font=('Arial', 10))
        style.map('Treeview', background=[('selected', '#0078d7')])
        style.configure("Treeview.Heading", font=('Arial', 11, 'bold'))

        vsb = ttk.Scrollbar(tree_container, orient="vertical")
        hsb = ttk.Scrollbar(tree_container, orient="horizontal")

        columns = [
            "Date", "ISO", "By", "Varient's", "Type", "of Deno/Emit",
            "Status", "Iteration", "Projects Details", "Dates", "Hours",
            "Network", "Sub-Activity", "Remarks", "Article No.",
            "Label No.", "ADP_Version name"
        ]

        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show='tree headings',
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )

        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)

        self.tree.column("#0", width=40, stretch=False)
        self.tree.heading("#0", text="№")

        for col in columns:
            self.tree.heading(col, text=col, anchor='w')
            self.tree.column(col, width=120, anchor='w')

        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')

        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)

        # ---------------- Status Color Tags ----------------
        self.tree.tag_configure('New', background='#E3F2FD')
        self.tree.tag_configure('Provide_test_currency', background='#FFF9C4')
        self.tree.tag_configure('Adapt', background='#E0F7FA')
        self.tree.tag_configure('Test', background='#F3E5F5')
        self.tree.tag_configure('SAT_entry', background='#FFE0B2')
        self.tree.tag_configure('Finalize', background='#C8E6C9')
        self.tree.tag_configure('Closed', background='#81C784')
        self.tree.tag_configure('On_hold', background='#E0E0E0')
        self.tree.tag_configure('Cancel', background='#E53935', foreground='white')

        # ---------------- Buttons ----------------
        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(fill='x', padx=10, pady=5)

        ttk.Button(btn_frame, text="✏️ Edit", command=self.load_for_edit).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🗑️ Delete", command=self.delete_task).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_tree).pack(side='left', padx=5)

        self.status_label = ttk.Label(btn_frame, font=('Arial', 10, 'bold'))
        self.status_label.pack(side='right')

    # ---------------- Helper: Status → Tag ----------------
    def get_status_tag(self, status):
        status = status.lower().strip()
        return {
            "new": "New",
            "provide test currency": "Provide_test_currency",
            "adapt": "Adapt",
            "test": "Test",
            "sat entry": "SAT_entry",
            "finalize": "Finalize",
            "closed": "Closed",
            "on hold": "On_hold",
            "cancel": "Cancel"
        }.get(status, "")

    # ---------------- Refresh Tree ----------------
    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        tasks = self.data_manager.get_all_tasks()

        for idx, task in enumerate(tasks):
            values = [task.get(col, '') for col in self.tree["columns"]]
            tag = self.get_status_tag(task.get("Status", ""))
            self.tree.insert('', 'end', text=str(idx + 1), values=values, tags=(tag,))

        self.status_label.config(text=f"Total Tasks: {len(tasks)}")

    # ---------------- Search Filter ----------------
    def filter_tasks(self, *args):
        term = self.search_var.get().lower()
        self.tree.delete(*self.tree.get_children())

        tasks = self.data_manager.get_all_tasks()
        count = 0

        for task in tasks:
            if term in ' '.join(str(v).lower() for v in task.values()):
                values = [task.get(col, '') for col in self.tree["columns"]]
                tag = self.get_status_tag(task.get("Status", ""))
                self.tree.insert('', 'end', text=str(count + 1), values=values, tags=(tag,))
                count += 1

        self.status_label.config(
            text=f"Showing {count} of {len(tasks)} tasks" if term else f"Total Tasks: {len(tasks)}"
        )

    # ---------------- Edit / Delete ----------------
    def load_for_edit(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to edit")
            return

        index = int(self.tree.item(selected[0])['text']) - 1
        tasks = self.data_manager.get_all_tasks()
        if 0 <= index < len(tasks):
            self.load_callback(tasks[index])

    def delete_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to delete")
            return

        if messagebox.askyesno("Confirm", "Delete this task?"):
            index = int(self.tree.item(selected[0])['text']) - 1
            tasks = self.data_manager.get_all_tasks()
            if 0 <= index < len(tasks):
                self.data_manager.delete_task(tasks[index])
                self.refresh_tree()

    # ---------------- Import / Export ----------------
    def import_from_excel(self):
        self.excel_handler.import_from_excel(self.refresh_tree)

    def export_to_excel(self):
        self.excel_handler.export_to_excel()

    def import_from_json(self):
        self.json_handler.import_from_json(self.refresh_tree)

    def export_to_json(self):
        self.json_handler.export_to_json()
