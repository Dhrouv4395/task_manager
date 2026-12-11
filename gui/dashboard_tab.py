import tkinter as tk
from tkinter import ttk
from collections import Counter
from datetime import datetime
from utils.chart_utils import ChartUtils

class DashboardTab:
    def __init__(self, notebook, data_manager):
        self.data_manager = data_manager
        self.chart_utils = ChartUtils()
        
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="📊 Dashboard")
        self.create_ui()
        self.update_dashboard()
    
    def create_ui(self):
        filter_frame = ttk.LabelFrame(self.frame, text="Dashboard Filters", padding=10)
        filter_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(filter_frame, text="View By:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.view_by_var = tk.StringVar(value="Overall")
        view_options = ["Overall", "By ISO", "By Status", "By Type", "By Date Range"]
        view_combo = ttk.Combobox(filter_frame, textvariable=self.view_by_var, 
                                  values=view_options, state='readonly', width=20)
        view_combo.grid(row=0, column=1, padx=5, pady=5)
        view_combo.bind('<<ComboboxSelected>>', lambda e: self.update_filter_options())
        
        ttk.Label(filter_frame, text="Filter:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.filter_var = tk.StringVar()
        self.filter_combo = ttk.Combobox(filter_frame, textvariable=self.filter_var, width=20)
        self.filter_combo.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Button(filter_frame, text="🔍 Apply", command=self.update_dashboard).grid(row=0, column=4, padx=5)
        ttk.Button(filter_frame, text="🔄 Reset", command=self.reset_filters).grid(row=0, column=5, padx=5)
        
        ttk.Label(filter_frame, text="Chart Type:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.chart_type_var = tk.StringVar(value="All Charts")
        chart_options = ["All Charts", "Status Only", "Type Only", "ISO Only", "Timeline Only"]
        chart_combo = ttk.Combobox(filter_frame, textvariable=self.chart_type_var,
                                   values=chart_options, state='readonly', width=20)
        chart_combo.grid(row=1, column=1, padx=5, pady=5)
        chart_combo.bind('<<ComboboxSelected>>', lambda e: self.update_dashboard())
        
        self.dashboard_canvas = tk.Canvas(self.frame, bg='#f5f5f5')
        dash_scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.dashboard_canvas.yview)
        self.dashboard_content = ttk.Frame(self.dashboard_canvas)
        
        self.dashboard_content.bind("<Configure>", 
                                   lambda e: self.dashboard_canvas.configure(scrollregion=self.dashboard_canvas.bbox("all")))
        
        self.dashboard_canvas.create_window((0, 0), window=self.dashboard_content, anchor="nw")
        self.dashboard_canvas.configure(yscrollcommand=dash_scrollbar.set)
        
        self.dashboard_canvas.pack(side="left", fill="both", expand=True)
        dash_scrollbar.pack(side="right", fill="y")
        
        self.view_by_var.trace('w', self.update_filter_options)
    
    def update_filter_options(self, *args):
        view_by = self.view_by_var.get()
        tasks = self.data_manager.get_all_tasks()
        
        if view_by == "By ISO":
            values = sorted(set(t.get('ISO', '') for t in tasks if t.get('ISO')))
        elif view_by == "By Status":
            values = sorted(set(t.get('Status', '') for t in tasks if t.get('Status')))
        elif view_by == "By Type":
            values = sorted(set(t.get('Type', '') for t in tasks if t.get('Type')))
        else:
            values = []
        
        self.filter_combo['values'] = values
        self.filter_var.set('')
    
    def reset_filters(self):
        self.view_by_var.set("Overall")
        self.filter_var.set('')
        self.chart_type_var.set("All Charts")
        self.update_dashboard()
    
    def get_filtered_tasks(self):
        view_by = self.view_by_var.get()
        filter_val = self.filter_var.get()
        tasks = self.data_manager.get_all_tasks()
        
        if view_by == "Overall" or not filter_val:
            return tasks
        
        filtered = []
        for task in tasks:
            if view_by == "By ISO" and task.get('ISO') == filter_val:
                filtered.append(task)
            elif view_by == "By Status" and task.get('Status') == filter_val:
                filtered.append(task)
            elif view_by == "By Type" and task.get('Type') == filter_val:
                filtered.append(task)
        
        return filtered if filtered else tasks
    
    def update_dashboard(self):
        for widget in self.dashboard_content.winfo_children():
            widget.destroy()
        
        filtered_tasks = self.get_filtered_tasks()
        
        if not filtered_tasks:
            ttk.Label(self.dashboard_content, text="No tasks available", 
                     font=('Arial', 14)).pack(pady=50)
            return
        
        title_text = f"Dashboard - {self.view_by_var.get()}"
        if self.filter_var.get():
            title_text += f": {self.filter_var.get()}"
        
        title_frame = ttk.Frame(self.dashboard_content)
        title_frame.pack(fill='x', padx=20, pady=10)
        ttk.Label(title_frame, text=title_text, font=('Arial', 16, 'bold')).pack()
        
        self.create_stats_cards(filtered_tasks)
        
        chart_type = self.chart_type_var.get()
        
        if chart_type == "All Charts":
            self.create_all_charts(filtered_tasks)
        elif chart_type == "Status Only":
            self.create_status_charts(filtered_tasks)
        elif chart_type == "Type Only":
            self.create_type_charts(filtered_tasks)
        elif chart_type == "ISO Only":
            self.create_iso_charts(filtered_tasks)
        elif chart_type == "Timeline Only":
            self.create_timeline_charts(filtered_tasks)
    
    def create_stats_cards(self, tasks):
        stats_frame = ttk.LabelFrame(self.dashboard_content, text="📈 Statistics", padding=20)
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        status_counts = Counter(t.get('Status', 'Unknown') for t in tasks)
        type_counts = Counter(t.get('Type', 'Unknown') for t in tasks)
        iso_counts = Counter(t.get('ISO', 'Unknown') for t in tasks)
        
        stats_data = [
            ("Total Tasks", len(tasks), "#4CAF50"),
            ("Completed", status_counts.get('Done', 0), "#2196F3"),
            ("In Progress", status_counts.get('PROGRESS', 0), "#FF9800"),
            ("Pending", status_counts.get('Pending', 0), "#F44336"),
            ("Unique ISOs", len(iso_counts), "#9C27B0"),
            ("Task Types", len(type_counts), "#00BCD4")
        ]
        
        stats_grid = ttk.Frame(stats_frame)
        stats_grid.pack()
        
        for idx, (label, value, color) in enumerate(stats_data):
            card = ttk.Frame(stats_grid, relief='raised', borderwidth=2)
            card.grid(row=idx // 3, column=idx % 3, padx=10, pady=10, sticky='nsew')
            
            ttk.Label(card, text=str(value), font=('Arial', 24, 'bold'), 
                     foreground=color).pack(pady=5)
            ttk.Label(card, text=label, font=('Arial', 11)).pack(pady=5)
    
    def create_all_charts(self, tasks):
        charts_frame = ttk.Frame(self.dashboard_content)
        charts_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        status_counts = Counter(t.get('Status', '') for t in tasks if t.get('Status'))
        type_counts = Counter(t.get('Type', '') for t in tasks if t.get('Type'))
        iso_counts = Counter(t.get('ISO', '') for t in tasks if t.get('ISO'))
        
        row1 = ttk.Frame(charts_frame)
        row1.pack(fill='x', pady=5)
        
        if status_counts:
            fig1 = self.chart_utils.create_pie_chart(status_counts, 'Status Distribution')
            self.chart_utils.embed_chart(fig1, row1, side='left')
        
        if type_counts:
            fig2 = self.chart_utils.create_bar_chart(type_counts, 'Task Types', 'Type', 'Count')
            self.chart_utils.embed_chart(fig2, row1, side='left')
        
        row2 = ttk.Frame(charts_frame)
        row2.pack(fill='x', pady=5)
        
        if iso_counts:
            top_isos = dict(sorted(iso_counts.items(), key=lambda x: x[1], reverse=True)[:10])
            fig3 = self.chart_utils.create_horizontal_bar(top_isos, 'Top 10 ISOs', 'Count')
            self.chart_utils.embed_chart(fig3, row2, side='left')
        
        date_counts = self.parse_timeline_data(tasks)
        if date_counts:
            fig4 = self.chart_utils.create_timeline(date_counts, 'Tasks Timeline (Monthly)')
            self.chart_utils.embed_chart(fig4, row2, side='left')
    
    def create_status_charts(self, tasks):
        charts_frame = ttk.Frame(self.dashboard_content)
        charts_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        status_counts = Counter(t.get('Status', '') for t in tasks if t.get('Status'))
        
        if status_counts:
            row = ttk.Frame(charts_frame)
            row.pack(fill='x', pady=5)
            
            fig1 = self.chart_utils.create_pie_chart(status_counts, 'Status Distribution')
            self.chart_utils.embed_chart(fig1, row, side='left')
            
            fig2 = self.chart_utils.create_bar_chart(status_counts, 'Status Breakdown', 'Status', 'Count')
            self.chart_utils.embed_chart(fig2, row, side='left')
    
    def create_type_charts(self, tasks):
        charts_frame = ttk.Frame(self.dashboard_content)
        charts_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        type_counts = Counter(t.get('Type', '') for t in tasks if t.get('Type'))
        
        if type_counts:
            row = ttk.Frame(charts_frame)
            row.pack(fill='x', pady=5)
            
            fig1 = self.chart_utils.create_pie_chart(type_counts, 'Type Distribution')
            self.chart_utils.embed_chart(fig1, row, side='left')
            
            fig2 = self.chart_utils.create_bar_chart(type_counts, 'Type Breakdown', 'Type', 'Count')
            self.chart_utils.embed_chart(fig2, row, side='left')
    
    def create_iso_charts(self, tasks):
        charts_frame = ttk.Frame(self.dashboard_content)
        charts_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        iso_counts = Counter(t.get('ISO', '') for t in tasks if t.get('ISO'))
        
        if iso_counts:
            row = ttk.Frame(charts_frame)
            row.pack(fill='x', pady=5)
            
            top_isos = dict(sorted(iso_counts.items(), key=lambda x: x[1], reverse=True)[:15])
            fig = self.chart_utils.create_horizontal_bar(top_isos, 'Top 15 ISOs', 'Task Count')
            self.chart_utils.embed_chart(fig, row, side='left')
    
    def create_timeline_charts(self, tasks):
        charts_frame = ttk.Frame(self.dashboard_content)
        charts_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        date_counts = self.parse_timeline_data(tasks)
        
        if date_counts:
            row = ttk.Frame(charts_frame)
            row.pack(fill='x', pady=5)
            
            fig = self.chart_utils.create_timeline(date_counts, 'Tasks Timeline (Monthly)')
            self.chart_utils.embed_chart(fig, row, side='left')
    
    def parse_timeline_data(self, tasks):
        date_counts = Counter()
        for task in tasks:
            date_str = task.get('Date', '')
            if date_str:
                try:
                    if isinstance(date_str, str):
                        if 'T' in date_str or ':' in date_str:
                            date_obj = datetime.strptime(date_str.split('T')[0].split()[0], '%Y-%m-%d')
                        else:
                            date_obj = datetime.strptime(date_str.split()[0], '%d/%m/%Y')
                        month_year = date_obj.strftime('%Y-%m')
                        date_counts[month_year] += 1
                except:
                    pass
        return date_counts
