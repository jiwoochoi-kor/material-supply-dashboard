æimport pandas as pd
import os

files = ['master.xlsx', 'stock_2512.xlsx']
base_dir = r"C:\Users\choij\.gemini"

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 10)
pd.set_option('display.width', 1000)

print("--- DEEP SHEET INSPECTION ---")
for f in files:
    path = os.path.join(base_dir, f)
    if os.path.exists(path):
        try:
            xl = pd.ExcelFile(path)
            for sheet in xl.sheet_names:
                print(f"\n[FILE: {f} | SHEET: {sheet}]")
                df = pd.read_excel(path, sheet_name=sheet, header=None, nrows=5)
                print(df)
        except Exception as e:
            print(f"Error reading {f}: {e}")
print("---------------------------")
æ*cascade0824file:///C:/Users/choij/.gemini/inspect_all_sheets.py