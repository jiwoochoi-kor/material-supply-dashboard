
# Implementation Plan - Dashboard Rebuild (Product Group Basis)

The goal is to rebuild the dashboard to center around "Product Group" (품목군) using the `master.xlsx` file as the source of truth, correcting column mappings that have shifted.

## User Review Required
> [!IMPORTANT]
> **Column Mapping Assumptions**:
> - **Product Group**: Column D (Index 3)
> - **SKU**: Column E (Index 4)
> - **Safety Stock**: Column G (Index 6)
> - **Item Name**: Column H (Index 7)
>
> If these mappings are incorrect, the data loading will fail or show wrong data.

## Proposed Changes

### Data Loading
#### [MODIFY] [data_loader.py](file:///c:/Users/choij/.gemini/data_loader.py)
- Update `load_data` function for `master.xlsx`:
    - Reads from row 5 (skiprows=4 is likely effectively header at row 5, data at row 6).
    - Selects columns [3, 4, 6, 7].
    - Renames to `['category', 'sku', 'safety_stock', 'item_name']`.
    - Ensures `safety_stock` is numeric (filling NaN with 0).

### Dashboard Logic
#### [MODIFY] [app.py](file:///c:/Users/choij/.gemini/app.py)
- Update "Operational Board" to show metrics aggregated by **Category** (Product Group).
- Add a new "Category Overview" section:
    - Table showing Shortage Count & Stock Level per Category.
- Keep existing filtering logic but ensure it uses the cleaned `category` from Master.

## Verification Plan

### Automated Tests
- Run `test_loader.py` (needs update to match new columns?)
    - I will check `test_loader.py` content first.
- Run `python data_loader.py` (if it has `__main__` block or I'll create a script) to verify data loaded count and sample rows.

### Manual Verification
- Run `streamlit run app.py` (via background command) and check if it crashes.
- Inspect the output of the loader script to confirm "Product Group" values are loaded (e.g., 'B2C', 'Export').
