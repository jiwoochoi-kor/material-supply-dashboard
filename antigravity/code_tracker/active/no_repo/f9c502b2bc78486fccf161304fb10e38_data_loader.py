 (import pandas as pd
import os
import numpy as np

DATA_DIR = r"C:\Users\choij\.gemini"

def load_data():
    """
    Robustly loads data from non-standard Excel layouts.
    Returns a dictionary of DataFrames.
    """
    dfs = {
        'master': pd.DataFrame(),
        'stock': pd.DataFrame(),
        'procurement': pd.DataFrame()
    }
    
    # ---------------------------------------------------------
    # 1. LOAD MASTER (Index-based)
    # ---------------------------------------------------------
    master_path = os.path.join(DATA_DIR, 'master.xlsx')
    if os.path.exists(master_path):
        try:
            # Skip 4 rows to get to data block (Row 5 has data)
            df_m = pd.read_excel(master_path, header=None, skiprows=4)

            if df_m.shape[1] >= 6:
                # Select specific columns
                # Index 2: SKU
                # Index 3: Name
                # Index 4: Category (e.g., 'ETC')
                # Index 5: Safety Stock
                df_m = df_m.iloc[:, [2, 3, 4, 5]]
                df_m.columns = ['sku', 'item_name', 'category', 'safe_stock_raw']
                
                # Drop rows where SKU is NaN
                df_m = df_m.dropna(subset=['sku'])
                df_m['sku'] = df_m['sku'].astype(str).str.strip()
                
                # Clean Category
                df_m['category'] = df_m['category'].astype(str).str.strip()
                
                # Safe Stock numeric
                df_m['safety_stock'] = pd.to_numeric(df_m['safe_stock_raw'], errors='coerce').fillna(0)
                df_m['std_lead_time'] = 7  # Default
                
                dfs['master'] = df_m
                print(f"[Loader] Master loaded: {len(df_m)} rows")
        except Exception as e:
            print(f"[Loader] Error master: {e}")

    # ---------------------------------------------------------
    # 2. LOAD STOCK (Index-based)
    # ---------------------------------------------------------
    stock_path = os.path.join(DATA_DIR, 'stock_2512.xlsx')
    if os.path.exists(stock_path):
        try:
            df_s = pd.read_excel(stock_path, sheet_name=0, header=None, skiprows=4)
            if df_s.shape[1] >= 13:
                # Col 2 -> SKU, Col 12 -> Qty
                df_s = df_s.iloc[:, [2, 12]]
                df_s.columns = ['sku', 'current_qty']
                
                df_s = df_s.dropna(subset=['sku'])
                df_s['sku'] = df_s['sku'].astype(str).str.strip()
                df_s['current_qty'] = pd.to_numeric(df_s['current_qty'], errors='coerce').fillna(0)
                
                # Sum if duplicate SKUs
                df_s = df_s.groupby('sku', as_index=False)['current_qty'].sum()
                dfs['stock'] = df_s
                print(f"[Loader] Stock loaded: {len(df_s)} rows")
        except Exception as e:
            print(f"[Loader] Error stock: {e}")

    # ---------------------------------------------------------
    # 3. LOAD PROCUREMENT (Summary View)
    # ---------------------------------------------------------
    proc_path = os.path.join(DATA_DIR, 'procurement.xlsx')
    if os.path.exists(proc_path):
        try:
            # Row 3 is Header (Years)
            df_p = pd.read_excel(proc_path, header=None, skiprows=3)
            
            if df_p.shape[1] >= 3:
                # Take Col 1 (Year) and Col 2 (Amount)
                df_p_clean = df_p.iloc[:, [1, 2]]
                df_p_clean.columns = ['year', 'total_amount']
                
                # Filter valid years
                df_p_clean['year'] = pd.to_numeric(df_p_clean['year'], errors='coerce')
                df_p_clean = df_p_clean.dropna(subset=['year'])
                
                # Create Mock Data for App Compatibility
                df_p_clean['po_no'] = 'SUMMARY'
                df_p_clean['sku'] = 'UNKNOWN'
                # Default Category for Summary Data (Since we don't know it)
                df_p_clean['category'] = 'Uncategorized' 
                
                # Set date to Dec 31
                df_p_clean['due_date'] = pd.to_datetime(df_p_clean['year'].astype(int).astype(str) + '-12-31')
                # Amount
                df_p_clean['total_amount'] = pd.to_numeric(df_p_clean['total_amount'], errors='coerce').fillna(0)
                
                dfs['procurement'] = df_p_clean
                print(f"[Loader] Procurement loaded: {len(df_p_clean)} rows")
        except Exception as e:
            print(f"[Loader] Error procurement: {e}")

    return dfs

def get_shortage_report(dfs):
    if dfs['master'].empty or dfs['stock'].empty:
        return pd.DataFrame()
    # Left join Master with Stock
    merged = pd.merge(dfs['master'], dfs['stock'], on='sku', how='left')
    merged['current_qty'] = merged['current_qty'].fillna(0)
    merged['shortage_qty'] = merged['safety_stock'] - merged['current_qty']
    return merged[merged['shortage_qty'] > 0]

def get_lead_time_analysis(dfs):
    return pd.DataFrame()
  *cascade08 4*cascade0846 *cascade0867*cascade087: *cascade08:<*cascade08<= *cascade08=>*cascade08>A *cascade08AG*cascade08GI *cascade08IJ*cascade08JK *cascade08KO*cascade08OP *cascade08PT*cascade08TV *cascade08VW*cascade08WY *cascade08YZ*cascade08Z^ *cascade08^a*cascade08ab *cascade08bd*cascade08de *cascade08ei*cascade08ij *cascade08jm*cascade08mt *cascade08t’*cascade08’“ *cascade08“¸*cascade08¸½ *cascade08½î*cascade08îï *cascade08ïğ*cascade08ğû *cascade08ûü*cascade08üı *cascade08ış*cascade08ş„ *cascade08„ˆ*cascade08ˆŠ *cascade08ŠŒ*cascade08Œ *cascade08*cascade08 *cascade08“*cascade08“¦ *cascade08¦ª*cascade08ª¬ *cascade08¬®*cascade08®° *cascade08°±*cascade08±² *cascade08²µ*cascade08µÀ *cascade08ÀÆ*cascade08ÆÉ *cascade08ÉË*cascade08ËÎ *cascade08ÎÒ*cascade08ÒÔ *cascade08ÔÖ*cascade08ÖÚ *cascade08ÚÜ*cascade08Üå *cascade08åõ *cascade08õ*cascade08– *cascade08–¯*cascade08¯¶ *cascade08¶Á*cascade08ÁÂ *cascade08Ââ*cascade08âÃ
 *cascade08Ã
Ä*cascade08Ä„ *cascade08„…*cascade08… *cascade08© *cascade08© ã' *cascade08ã'ã'*cascade08ã' ( *cascade082-file:///C:/Users/choij/.gemini/data_loader.py