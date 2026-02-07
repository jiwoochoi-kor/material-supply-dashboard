# Material Purchasing Dashboard MVP Walkthrough

## Overview
This dashboard visualizes material purchasing data, highlighting shortages and lead time delays.
It is built with **Streamlit** and reads directly from your Excel files.

## Prerequisites
- **Python 3.x** must be installed.
- **Excel Files**: The following files must lie in `C:\Users\choij\.gemini\`:
    - `master.xlsx` (Standard Info)
    - `stock_2512.xlsx` (Inventory)
    - `procurement.xlsx` (Purchasing History)

## How to Run

### Method 1: One-Click Script
1.  Double-click `run_app.bat` in this folder.
2.  It will install necessary libraries (`pandas`, `streamlit`, etc.) automatically.
3.   The browser should open the dashboard.

### Method 2: Manual Command
Open a terminal (cmd/PowerShell) in this folder and run:
```bash
pip install pandas streamlit openpyxl plotly
streamlit run app.py
```

## Features

### 1. Operational Board
- **KPIs**: See real-time Shortages and Today's Incoming POs.
- **Shortage Alerts**: A red-highlighted table showing items where `Current Stock` < `Safety Stock`.

### 2. Supply Chain Analysis
- **Vendor Performance**: Histogram showing which vendors are delivering early vs. late.
- **Top Delays**: List of "Worst Offenders" (Items with highest average delay).

### 3. Monthly Review
- **Trend**: Bar chart showing total purchasing spend by month.

## Configuration
If your Excel column names change, open `data_loader.py` and edit the `COL_MAP` dictionary at the top.
