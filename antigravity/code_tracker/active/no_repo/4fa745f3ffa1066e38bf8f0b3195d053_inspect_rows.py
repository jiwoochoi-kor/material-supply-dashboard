Äimport pandas as pd
import os

files = ['master.xlsx', 'stock_2512.xlsx', 'procurement.xlsx']
base_dir = r"C:\Users\choij\.gemini"

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 20)
pd.set_option('display.width', 1000)

print("--- ROW INSPECTION ---")
for f in files:
    path = os.path.join(base_dir, f)
    if os.path.exists(path):
        try:
            print(f"\n[FILE: {f}]")
            # Read first 10 rows as is (header=None means reads all rows as data)
            df = pd.read_excel(path, header=None, nrows=10)
            print(df)
        except Exception as e:
            print(f"Error reading {f}: {e}")
print("----------------------")
Ä*cascade082.file:///C:/Users/choij/.gemini/inspect_rows.py