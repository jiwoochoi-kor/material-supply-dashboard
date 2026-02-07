# Deployment Walkthrough

The Streamlit application has been successfully deployed to Firebase Hosting using **st-lite**. This approach allows the app to run entirely in the web browser without requiring complex backend infrastructure (Cloud Run/Docker).

## Deployment Details

- **Project ID**: `scm2025-788b2`
- **URL**: [https://scm2025-788b2.web.app](https://scm2025-788b2.web.app)
- **Method**: Firebase Hosting + st-lite (WebAssembly)

## Files Deployed
All files in the `public/` directory were uploaded:
- `app.py` (Main application)
- `data_loader.py` (Patched for web compatibility)
- `master.xlsx`, `stock_2512.xlsx`, `procurement.xlsx` (Data files)
- `requirements.txt`
- `index.html` (st-lite wrapper)

## Troubleshooting & Fixes

### Dataframe Serialization Error (FastParquet)
**Issue**: The app crashed with `ValueError: Can't infer object conversion type` when displaying the shortage report.
**Cause**: Mixed types in `sku` or `item_name` columns (e.g., numbers and strings), or NaN values, caused `fastparquet` (used by Streamlit for data transfer) to fail in the Pyodide environment. Simple `astype(str)` was insufficient if NaNs were present.
**Fix**: Implemented robust type enforcement in `data_loader.py`:
1.  **Fill NaNs**: `fillna("")` for strings, `fillna(0.0)` for numbers.
2.  **Force Conversion**: Used `.apply(str)` for object columns and `pd.to_numeric` for numbers.

```python
# 1. Fill NaNs and force string conversion
merged['sku'] = merged['sku'].fillna("").apply(str)
merged['item_name'] = merged['item_name'].fillna("").apply(str)

# 2. Ensure numerics are floats (not objects)
merged['current_qty'] = pd.to_numeric(merged['current_qty'], errors='coerce').fillna(0.0)
# ...
```

## How to Update
To deploy changes, modify the files in the root directory and then run:

1.  **Copy updated files to public**:
    ```powershell
    copy app.py public/
    copy data_loader.py public/
    # etc...
    ```
    *Note: `data_loader.py` in `public/` must have `DATA_DIR = "."`*

2.  **Deploy**:
    ```powershell
    firebase deploy --only hosting
    ```
