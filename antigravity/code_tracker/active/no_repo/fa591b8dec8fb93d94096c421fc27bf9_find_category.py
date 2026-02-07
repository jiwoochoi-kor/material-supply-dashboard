�import pandas as pd
import os

path = r"C:\Users\choij\.gemini\master.xlsx"
print("--- SEARCHING FOR CATEGORY HEADER ---")
try:
    # Read first 10 rows
    df = pd.read_excel(path, header=None, nrows=10)
    print(df)
    
    # Check for keywords in row values
    keywords = ['Category', '카테고리', '구분', 'Classification', 'Class']
    for idx, row in df.iterrows():
        for col_idx, val in enumerate(row):
            if isinstance(val, str) and any(k in val for k in keywords):
                print(f"FOUND KEYWORD '{val}' at Row {idx}, Col {col_idx}")
except Exception as e:
    print(f"Error: {e}")
print("-------------------------------------")
�*cascade082/file:///C:/Users/choij/.gemini/find_category.py