from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ChartUtils:
    def __init__(self):
        self.colors = ['#4CAF50', '#FF9800', '#F44336', '#2196F3', '#9C27B0', 
                      '#00BCD4', '#FFEB3B', '#795548', '#607D8B', '#E91E63']
    
    def create_pie_chart(self, data, title):
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        ax.pie(data.values(), labels=data.keys(), autopct='%1.1f%%',
               colors=self.colors[:len(data)], startangle=90)
        ax.set_title(title, fontsize=12, fontweight='bold')
        
        return fig
    
    def create_bar_chart(self, data, title, xlabel, ylabel):
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        bars = ax.bar(range(len(data)), list(data.values()), 
                     color='#2196F3', alpha=0.8)
        ax.set_xticks(range(len(data)))
        ax.set_xticklabels(list(data.keys()), rotation=45, ha='right')
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.grid(axis='y', alpha=0.3)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom')
        
        fig.tight_layout()
        return fig
    
    def create_horizontal_bar(self, data, title, xlabel):
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        y_pos = range(len(data))
        ax.barh(y_pos, list(data.values()), color='#4CAF50', alpha=0.8)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(list(data.keys()))
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.set_xlabel(xlabel)
        ax.grid(axis='x', alpha=0.3)
        
        fig.tight_layout()
        return fig
    
    def create_timeline(self, data, title):
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        sorted_dates = sorted(data.items())
        dates, counts = zip(*sorted_dates)
        
        ax.plot(dates, counts, marker='o', linewidth=2, markersize=6, color='#FF9800')
        ax.fill_between(range(len(dates)), counts, alpha=0.3, color='#FF9800')
        ax.set_xticks(range(len(dates)))
        ax.set_xticklabels(dates, rotation=45, ha='right')
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.set_ylabel('Task Count')
        ax.grid(True, alpha=0.3)
        
        fig.tight_layout()
        return fig
    
    def embed_chart(self, fig, parent, side='left'):
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        canvas.get_tk_widget().pack(side=side, padx=10)