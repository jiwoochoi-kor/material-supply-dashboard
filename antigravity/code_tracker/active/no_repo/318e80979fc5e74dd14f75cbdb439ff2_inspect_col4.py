Ï
import pandas as pd
import os

base_dir = r"C:\Users\choij\.gemini"
file_path = os.path.join(base_dir, 'master.xlsx')

print(f"Inspecting Col 4 in {file_path}...")
try:
    # Read ignoring header to use index
    df = pd.read_excel(file_path, header=None, skiprows=5)
    
    # Col 4 is index 4? (0-based)
    # data_loader uses iloc[:, [2, 3, 4, 5]] -> indices 2,3,4,5
    # So let's check index 4.
    
    print("\n[Column 4 Unique Values (First 20)]")
    col4_vals = df.iloc[:, 7].unique() 
    # Wait, earlier I saw row 4 has `A SKU` at some index.
    # Let's just print column 0 to 10 of first 5 data rows.
    
    print(df.iloc[:5, :10].to_string())
    
    # Also print the row that looks like header (Row 4 in 0-based index of file)
    df_head = pd.read_excel(file_path, header=None, nrows=5)
    print("\n[Potential Header Row (Index 4)]")
    print(df_head.iloc[4, :].tolist())

except Exception as e:
    print(f"Error: {e}")
Ï*cascade082.file:///c:/Users/choij/.gemini/inspect_col4.py