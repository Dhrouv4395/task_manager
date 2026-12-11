import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from tkinter import filedialog, messagebox
from datetime import datetime

class ExcelHandler:
    def __init__(self, data_manager):
        self.data_manager = data_manager
    
    def import_from_excel(self, refresh_callback):
        filename = filedialog.askopenfilename(
            title="Select Excel file to import",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            df = pd.read_excel(filename)
            
            column_mapping = {
                'Date': 'Date', 'ISO': 'ISO', 'By': 'By', "Varient's": "Varient's",
                'Type': 'Type', 'of Deno/Emit': 'of Deno/Emit', 'Status': 'Status',
                'Iteration': 'Iteration', 'Projects Details': 'Projects Details',
                'Dates': 'Dates', 'Hours': 'Hours', 'Network': 'Network',
                'Sub-Activity': 'Sub-Activity', 'Remarks': 'Remarks',
                'Article No.': 'Article No.', 'Label No.': 'Label No.',
                'ADP_Version name': 'ADP_Version name'
            }
            
            imported_count = 0
            for idx, row in df.iterrows():
                task = {}
                for excel_col, app_col in column_mapping.items():
                    if excel_col in df.columns:
                        value = row[excel_col]
                        task[app_col] = '' if pd.isna(value) else str(value)
                    else:
                        task[app_col] = ''
                
                task['_id'] = len(self.data_manager.tasks) + imported_count
                task['_created'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                task['_source'] = 'excel_import'
                
                self.data_manager.tasks.append(task)
                imported_count += 1
            
            self.data_manager.save_data()
            refresh_callback()
            messagebox.showinfo("Success", f"Imported {imported_count} tasks from Excel!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import Excel:\n{str(e)}")
    
    def export_to_excel(self):
        if not self.data_manager.tasks:
            messagebox.showwarning("Warning", "No tasks to export!")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        )
        
        if not filename:
            return
        
        try:
            df = pd.DataFrame(self.data_manager.tasks)
            
            columns_order = [
                'Date', 'ISO', 'By', "Varient's", 'Type', 'of Deno/Emit', 
                'Status', 'Iteration', 'Projects Details', 'Dates', 'Hours',
                'Network', 'Sub-Activity', 'Remarks', 'Article No.', 
                'Label No.', 'ADP_Version name'
            ]
            
            export_columns = [col for col in columns_order if col in df.columns]
            df_export = df[export_columns]
            df_export.to_excel(filename, index=False, engine='openpyxl')
            
            wb = openpyxl.load_workbook(filename)
            ws = wb.active
            
            header_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
            header_font = Font(bold=True)
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            for column in ws.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column[0].column_letter].width = adjusted_width
            
            wb.save(filename)
            messagebox.showinfo("Success", f"Exported {len(self.data_manager.tasks)} tasks!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export Excel:\n{str(e)}")