Òimport pandas as pd
import os

files = ['master.xlsx', 'stock_2512.xlsx', 'procurement.xlsx']
base_dir = r"C:\Users\choij\.gemini"

print("--- COLUMN INSPECTION ---")
for f in files:
    path = os.path.join(base_dir, f)
    if os.path.exists(path):
        try:
            df = pd.read_excel(path, parse_dates=False, nrows=5)
            print(f"\n[FILE: {f}]")
            print(f"Columns: {df.columns.tolist()}")
        except Exception as e:
            print(f"Error reading {f}: {e}")
    else:
        print(f"File not found: {f}")
print("-------------------------")
Ò*cascade0821file:///C:/Users/choij/.gemini/inspect_headers.py