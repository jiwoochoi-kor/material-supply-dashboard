�
import pandas as pd
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Searching '품목군' in {file_path}...")
try:
    # Read first 20 rows
    df = pd.read_excel(file_path, header=None, nrows=20)
    
    found = False
    for r_idx, row in df.iterrows():
        for c_idx, val in enumerate(row):
            if isinstance(val, str) and "품목군" in val:
                print(f"Found '품목군' at Row: {r_idx}, Col: {c_idx}, Value: {val}")
                found = True
                
                # Print the whole row to understand context
                print(f"Row {r_idx} values: {row.tolist()}")
    
    if not found:
        print("'품목군' not found in first 20 rows.")
        
except Exception as e:
    print(f"Error: {e}")
�*cascade082-file:///c:/Users/choij/.gemini/find_header.py