�2import pandas as pd
import os

# ==========================================
# [CONFIGURATION] COLUMN MAPPING
# ==========================================
# Adjust these values if your Excel column names differ.
COL_MAP = {
    'master': {
        'sku': '품목코드',      # Master file SKU column
        'name': '품목명',       # Master file Item Name
        'category': '카테고리', # Master file Category
        'safety_stock': '안전재고', # Master file Safety Stock
        'std_lead_time': '표준 리드타임' # Master file Lead Time
    },
    'stock': {
        'sku': '품목코드',      # Stock file SKU column
        'qty': '현재고수량'     # Stock file Quantity column
    },
    'procurement': {
        'po_no': '발주번호',    # PO Number
        'sku': '품목코드',      # SKU
        'vendor': '거래처명',   # Vendor Name
        'po_date': '발주자',    # PO Date (Assuming '발주자' might be date or we look for a date col. ADJUST AS NEEDED)
        # Note: If '발주자' is 'Ordered By', we need a Date column. 
        # I will assume there is a '발주일자' or similar if '발주자' is a person. 
        # For this MVP, I'll allow flexible lookup or defaults.
        'due_date': '납기예정일', # Expected Delivery Date
        'receive_date': '실입고일', # Actual Receive Date
        'po_qty': '발주수량',    # PO Quantity
        'recv_qty': '입고수량',  # Received Quantity
        'unit_price': '단가',    # Unit Price
        'total_amount': '금액'   # Total Amount (if exists, else calculated)
    }
}

DATA_DIR = r"C:\Users\choij\.gemini"

def load_data():
    """
    Loads master, stock, and procurement data from Excel files.
    Returns a dictionary of cleaned DataFrames.
    """
    files = {
        'master': 'master.xlsx',
        'stock': 'stock_2512.xlsx',
        'procurement': 'procurement.xlsx'
    }
    
    dfs = {}
    
    # 1. Load Master Data
    master_path = os.path.join(DATA_DIR, files['master'])
    if os.path.exists(master_path):
        df_m = pd.read_excel(master_path)
        # Standardize Columns
        df_m = df_m.rename(columns={
            COL_MAP['master']['sku']: 'sku',
            COL_MAP['master']['name']: 'item_name',
            COL_MAP['master']['category']: 'category',
            COL_MAP['master']['safety_stock']: 'safety_stock',
            COL_MAP['master']['std_lead_time']: 'std_lead_time'
        })
        # Ensure SKU is string for merging
        df_m['sku'] = df_m['sku'].astype(str).str.strip()
        dfs['master'] = df_m
    else:
        dfs['master'] = pd.DataFrame() # Empty if not found

    # 2. Load Stock Data
    stock_path = os.path.join(DATA_DIR, files['stock'])
    if os.path.exists(stock_path):
        df_s = pd.read_excel(stock_path)
        df_s = df_s.rename(columns={
            COL_MAP['stock']['sku']: 'sku',
            COL_MAP['stock']['qty']: 'current_qty'
        })
        df_s['sku'] = df_s['sku'].astype(str).str.strip()
        # Group by SKU in case of multiple warehouse records
        df_s = df_s.groupby('sku')['current_qty'].sum().reset_index()
        dfs['stock'] = df_s
    else:
        dfs['stock'] = pd.DataFrame()

    # 3. Load Procurement Data
    proc_path = os.path.join(DATA_DIR, files['procurement'])
    if os.path.exists(proc_path):
        df_p = pd.read_excel(proc_path)
        df_p = df_p.rename(columns={
            COL_MAP['procurement']['po_no']: 'po_no',
            COL_MAP['procurement']['sku']: 'sku',
            COL_MAP['procurement']['vendor']: 'vendor',
            COL_MAP['procurement']['due_date']: 'due_date',
            COL_MAP['procurement']['receive_date']: 'receive_date',
            COL_MAP['procurement']['po_qty']: 'po_qty',
            COL_MAP['procurement']['recv_qty']: 'recv_qty',
            COL_MAP['procurement']['unit_price']: 'unit_price'
        })
        df_p['sku'] = df_p['sku'].astype(str).str.strip()
        
        # Convert Dates
        for col in ['due_date', 'receive_date']:
            if col in df_p.columns:
                df_p[col] = pd.to_datetime(df_p[col], errors='coerce')

        # Filter by Master SKU (Scope Requirement)
        if not dfs['master'].empty:
            valid_skus = set(dfs['master']['sku'].unique())
            df_p = df_p[df_p['sku'].isin(valid_skus)]
            
        dfs['procurement'] = df_p
    else:
        dfs['procurement'] = pd.DataFrame()

    return dfs

def get_shortage_report(dfs):
    """
    Calculates shortages: Where Current Stock < Safety Stock.
    """
    if dfs['master'].empty or dfs['stock'].empty:
        return pd.DataFrame()
    
    # Left Join Master with Stock
    merged = pd.merge(dfs['master'], dfs['stock'], on='sku', how='left')
    merged['current_qty'] = merged['current_qty'].fillna(0)
    
    # Calculate Shortage
    merged['shortage_qty'] = merged['safety_stock'] - merged['current_qty']
    merged['status'] = merged.apply(lambda x: 'SHORTAGE' if x['shortage_qty'] > 0 else 'OK', axis=1)
    
    # Filter only Shortages
    shortage_df = merged[merged['status'] == 'SHORTAGE'].copy()
    return shortage_df

def get_lead_time_analysis(dfs):
    """
    Analyzes Lead Time delays.
    """
    if dfs['procurement'].empty or dfs['master'].empty:
        return pd.DataFrame()
    
    df_p = dfs['procurement'].copy()
    df_m = dfs['master'][['sku', 'std_lead_time']].copy()
    
    # Merge with Master to get Std Lead Time
    merged = pd.merge(df_p, df_m, on='sku', how='inner')
    
    # We need PO Date to calc actual lead time. 
    # IF PO Date is missing, we might use Due Date - Std Lead Time? No, that's circular.
    # For now, let's assume we can calculate Delay = Receive Date - Due Date (Lateness)
    # And Actual Lead Time requires a PO Date column. I'll stick to 'Delay Days' based on Due Date for MVP reliability.
    
    merged['delay_days'] = (merged['receive_date'] - merged['due_date']).dt.days
    
    # If not received yet, delay is Today - Due Date (if due date passed)
    today = pd.Timestamp.now()
    not_received_mask = merged['receive_date'].isna() & (merged['due_date'] < today)
    merged.loc[not_received_mask, 'delay_days'] = (today - merged['due_date']).dt.days
    
    return merged
�22-file:///c:/Users/choij/.gemini/data_loader.py