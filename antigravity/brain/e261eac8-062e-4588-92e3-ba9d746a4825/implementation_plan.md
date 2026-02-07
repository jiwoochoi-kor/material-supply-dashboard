# Implementation Plan: Material Purchasing Dashboard MVP (Streamlit)

## Goal
Build a functional MVP of the Material Purchasing & Supply Status Dashboard using **Streamlit**. The app will visualize data from Excel files (`master.xlsx`, `procurement.xlsx`, `stock_2512.xlsx`) to provide insights on shortages, lead time delays, and monthly purchasing trends.

## User Review Required
> [!IMPORTANT]
> **Data Access**: The application assumes local access to `C:\Users\choij\.gemini\` for reading Excel files.
> **Column Names**: Since I haven't successfully validated the exact column names programmatically yet, the code will use the **assumed schema** defined in the PRD. I will add a "Schema Mapping" configuration section at the top of the code to easily adjust column names if they differ.

## Proposed Tech Stack
- **Language**: Python 3.x
- **Framework**: Streamlit
- **Data Manipulation**: Pandas
- **Visualization**: Plotly Express (interactive charts) or Streamlit native charts

## Proposed Changes

### 1. Data Loading & Processing Module
#### [NEW] `data_loader.py`
- Functions to load the three specific Excel files.
- **Data Validation**: Check for required columns.
- **Preprocessing Logic**:
    - **Master Filter**: Filter all datasets to only include SKUs present in `master.xlsx`.
    - **Lead Time Calc**: Calculate `Actual Lead Time` = `Receive Date` - `PO Date`.
    - **Shortage Calc**: `Safety Stock` (Master) - `Current Stock` (Stock File).
    - **Monthly Aggregation**: Group by month for cost and quantity stats.

### 2. Main Dashboard Application
#### [NEW] `app.py`
- **Sidebar**:
    - File status indicators (Green/Red if files found).
    - Date range filter.
    - Category filter (from Master data).
- **Tab 1: Operational Board (Real-time)**
    - **KPI Cards**: Today's Incoming (Count), Shortage Alerts (Count), Delayed POs (Count).
    - **Shortage Grid**: Dataframe showing items where `Current Stock` < `Safety Stock`.
- **Tab 2: Supply Chain Analysis (Lead Time)**
    - **Scatter Plot**: Standard Lead Time vs. Actual Lead Time by Supplier.
    - **Delay Rate Chart**: Top N Suppliers/SKUs with highest delay frequency.
- **Tab 3: Monthly Review**
    - **KPIs**: Total Spend, Total Received Qty for selected month.
    - **Trend Chart**: Line chart of Monthly Purchase Amount.

## Verification Plan

### Automated Tests
- None for MVP.

### Manual Verification
1.  **File Check**: Ensure app does not crash if files are missing (show friendly error).
2.  **Logic Check**: Compare a known "Shortage" item from Excel manually with the Dashboard display.
3.  **Filter Check**: Verify that excluding a category in the sidebar removes it from the charts.
