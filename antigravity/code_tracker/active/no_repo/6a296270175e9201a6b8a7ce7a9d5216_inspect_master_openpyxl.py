�
import openpyxl
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Loading {file_path} with openpyxl...")
try:
    wb = openpyxl.load_workbook(file_path, data_only=True)
    ws = wb.active
    
    print("--- First 10 Rows ---")
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=10, values_only=True), 1):
        row_str = []
        for c_idx, val in enumerate(row, 0): # 0-based column index
            val_str = str(val).strip() if val is not None else ""
            if val_str:
                row_str.append(f"[{c_idx}]{val_str}")
                
            if "품목군" in val_str or "Product" in val_str:
                print(f"!!! FOUND '품목군' matched at Row {r_idx}, Col {c_idx} (Value: {val_str}) !!!")
        
        print(f"Row {r_idx}: {', '.join(row_str)}")
        
except Exception as e:
    print(f"Error: {e}")
�*cascade0829file:///c:/Users/choij/.gemini/inspect_master_openpyxl.py