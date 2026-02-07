Î
import openpyxl
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Inspecting candidates in {file_path}...")
try:
    wb = openpyxl.load_workbook(file_path, data_only=True)
    ws = wb.active
    
    # Header logic suggests row 5 (1-based index 5) is header?
    # Let's inspect rows 6 to 25
    print("\n[Data Inspection Rows 6-25]")
    print(f"{'Row':<4} | {'[2]':<10} | {'[3]':<10} | {'[4] (SKU?)':<15} | {'[7] (Name?)':<30} | {'[10]':<10}")
    print("-" * 80)
    
    for r_idx, row in enumerate(ws.iter_rows(min_row=6, max_row=25, values_only=True), 6):
        # row is a tuple, indices are 0-based
        c2 = str(row[2]).strip() if row[2] else ""
        c3 = str(row[3]).strip() if row[3] else ""
        c4 = str(row[4]).strip() if row[4] else ""
        c7 = str(row[7]).strip() if row[7] else ""
        c10 = str(row[10]).strip() if row[10] else ""
        
        print(f"{r_idx:<4} | {c2:<10} | {c3:<10} | {c4:<15} | {c7[:28]:<30} | {c10:<10}")

except Exception as e:
    print(f"Error: {e}")
Î*cascade0824file:///c:/Users/choij/.gemini/inspect_candidates.py