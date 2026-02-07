å
import pandas as pd
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Loading {file_path}...")
try:
    # Load first 10 rows without header to see layout
    df = pd.read_excel(file_path, header=None, nrows=10)
    print(df.to_string())
except Exception as e:
    print(f"Error: {e}")
å*cascade082:file:///c:/Users/choij/.gemini/inspect_master_structure.py