°
import pandas as pd
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Analyzing columns in {file_path}...")
try:
    # Read data assuming header is at row 4 (0-indexed), so skiprows=4
    # But usually header is processed automatically.
    # Let's read without header and skip 5 rows to get PURE DATA
    df = pd.read_excel(file_path, header=None, skiprows=5)
    
    print(f"Data Shape: {df.shape}")
    
    # Check first 20 columns
    for i in range(min(20, df.shape[1])):
        col_data = df.iloc[:, i].dropna()
        unique_vals = col_data.unique()
        n_unique = len(unique_vals)
        
        print(f"\n[Column {i}] Unique Count: {n_unique}")
        if n_unique < 20:
            print(f"Values: {unique_vals}")
        else:
            print(f"First 5: {col_data.head(5).tolist()}")

except Exception as e:
    print(f"Error: {e}")
°*cascade0821file:///c:/Users/choij/.gemini/analyze_columns.py