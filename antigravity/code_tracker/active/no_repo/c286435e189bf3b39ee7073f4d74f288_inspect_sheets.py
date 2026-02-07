ûimport pandas as pd
import os

files = ['master.xlsx', 'stock_2512.xlsx', 'procurement.xlsx']
base_dir = r"C:\Users\choij\.gemini"

print("--- SHEET INSPECTION ---")
for f in files:
    path = os.path.join(base_dir, f)
    if os.path.exists(path):
        try:
            xl = pd.ExcelFile(path)
            print(f"\n[FILE: {f}]")
            print(f"Sheets: {xl.sheet_names}")
        except Exception as e:
            print(f"Error reading {f}: {e}")
print("------------------------")
û*cascade0820file:///C:/Users/choij/.gemini/inspect_sheets.py