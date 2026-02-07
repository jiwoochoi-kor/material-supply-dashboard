�:import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import data_loader

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Material Purchasing Dashboard",
    page_icon="📦",
    layout="wide"
)

# ==========================================
# DATA LOADING
# ==========================================
@st.cache_data
def load_all_data():
    return data_loader.load_data()

dfs = load_all_data()

# Check data availability
if dfs['master'].empty:
    st.error("❌ 'master.xlsx' not found or empty. Please upload the file to `C:\\Users\\choij\\.gemini`.")
    st.stop()
if dfs['procurement'].empty:
    st.warning("⚠️ 'procurement.xlsx' not found. Transaction data will be empty.")
if dfs['stock'].empty:
    st.warning("⚠️ 'stock_2512.xlsx' not found. Inventory data will be empty.")

# ==========================================
# SIDEBAR CONTROLS
# ==========================================
st.sidebar.title("🔍 Filter Options")

# Date Range Filter (Applied to Procurement Data)
if not dfs['procurement'].empty:
    min_date = dfs['procurement']['due_date'].min()
    max_date = dfs['procurement']['due_date'].max()
    if pd.isna(min_date): min_date = pd.Timestamp.now()
    if pd.isna(max_date): max_date = pd.Timestamp.now()
    
    start_date, end_date = st.sidebar.date_input(
        "📅 Date Range (Due Date)",
        [min_date, max_date]
    )

# Category Filter (Applied to All Views)
categories = dfs['master']['category'].unique().tolist() if 'category' in dfs['master'].columns else []
selected_categories = st.sidebar.multiselect("📂 Category", categories, default=categories)

# Apply Master Filter (Category)
filtered_master = dfs['master'][dfs['master']['category'].isin(selected_categories)]
valid_skus = set(filtered_master['sku'])

# ==========================================
# MAIN TABS
# ==========================================
tab1, tab2, tab3 = st.tabs(["🚀 Operational Board", "📉 Supply Chain Analysis", "📅 Monthly Review"])

# --------------------------------------------------------------------------------
# TAB 1: OPERATIONAL BOARD (Day-to-Day)
# --------------------------------------------------------------------------------
with tab1:
    st.markdown("### 🚦 Real-time Status")
    
    # 1. KPI Cards
    col1, col2, col3 = st.columns(3)
    
    # Shortages
    shortage_df = data_loader.get_shortage_report({'master': filtered_master, 'stock': dfs['stock']})
    shortage_count = len(shortage_df)
    
    # Today's Incoming
    today = pd.Timestamp.now().normalize()
    if not dfs['procurement'].empty:
        # Filter by SKU and Date
        proc_view = dfs['procurement'][dfs['procurement']['sku'].isin(valid_skus)]
        today_incoming = proc_view[proc_view['due_date'].dt.normalize() == today]
        today_incoming_count = len(today_incoming)
        
        # Delayed (Overdue & Not Received)
        delayed = proc_view[
            (proc_view['due_date'] < today) & 
            (proc_view['receive_date'].isna())
        ]
        delayed_count = len(delayed)
    else:
        today_incoming_count = 0
        delayed_count = 0
        
    col1.metric("🚨 Shortage Items", f"{shortage_count} SKUs", delta_color="inverse")
    col2.metric("🚛 Today's Incoming", f"{today_incoming_count} POs")
    col3.metric("⚠️ Overdue Orders", f"{delayed_count} POs", delta_color="inverse")
    
    # 2. Shortage Alert Table
    st.markdown("#### ⚠️ Stock Shortage Alerts (Safety Stock Violation)")
    if not shortage_df.empty:
        st.dataframe(
            shortage_df[['sku', 'item_name', 'current_qty', 'safety_stock', 'shortage_qty']]
            .sort_values('shortage_qty', ascending=False)
            .style.background_gradient(cmap='Reds', subset=['shortage_qty']),
            use_container_width=True
        )
    else:
        st.success("✅ No shortages detected based on current stock levels.")

# --------------------------------------------------------------------------------
# TAB 2: SUPPLY CHAIN ANALYSIS (Lead Time & Reliability)
# --------------------------------------------------------------------------------
with tab2:
    st.markdown("### 📊 Lead Time & Vendor Performance")
    
    analysis_df = data_loader.get_lead_time_analysis({'master': filtered_master, 'procurement': dfs['procurement']})
    
    if not analysis_df.empty:
        # Filter by date range
        mask = (analysis_df['due_date'].dt.date >= start_date) & (analysis_df['due_date'].dt.date <= end_date)
        analysis_view = analysis_df[mask]

        if not analysis_view.empty:
            # 1. Delay Distribution Chart
            fig_hist = px.histogram(
                analysis_view, 
                x="delay_days", 
                color="vendor",
                nbins=20,
                title="Delay Distribution by Vendor (Negative = Early, Positive = Late)",
                labels={"delay_days": "Days Late"}
            )
            st.plotly_chart(fig_hist, use_container_width=True)
            
            # 2. Worst Offenders Table
            worst_skus = analysis_view.groupby(['sku', 'vendor'])['delay_days'].mean().reset_index()
            worst_skus = worst_skus.sort_values('delay_days', ascending=False).head(10)
            
            st.markdown("#### 🐢 Top 10 Delayed Items (Avg Days Late)")
            st.table(worst_skus)
        else:
            st.info("No data found for the selected date range.")
    else:
        st.info("Insufficient data for analysis (Need Procurement & Master data).")

# --------------------------------------------------------------------------------
# TAB 3: MONTHLY REVIEW (Closing)
# --------------------------------------------------------------------------------
with tab3:
    st.markdown("### 📅 Monthly Purchase Closing")
    
    if not dfs['procurement'].empty:
        # Prepare Monthly Data
        period_df = dfs['procurement'][dfs['procurement']['sku'].isin(valid_skus)].copy()
        
        # Ensure we have total amount
        if 'total_amount' not in period_df.columns:
            period_df['total_amount'] = period_df['po_qty'] * period_df['unit_price']
            
        # Group by Month (using Due Date or Receive Date? Typically Receive Date for financial closing)
        # Using Receive Date for "Actual Spending", Due Date for "Planned Spending"
        # Let's use Due Date for now as 'Purchase Plan' vs 'Actual' is complex
        period_df['month'] = period_df['due_date'].dt.to_period('M').astype(str)
        
        monthly_stats = period_df.groupby('month').agg(
            total_spend=('total_amount', 'sum'),
            po_count=('po_no', 'nunique')
        ).reset_index()
        
        # Chart
        fig_trend = px.bar(
            monthly_stats, 
            x='month', 
            y='total_spend',
            text_auto='.2s',
            title="Monthly Purchasing Trend (Based on Due Date)",
            color='total_spend'
        )
        st.plotly_chart(fig_trend, use_container_width=True)
        
        st.markdown("#### 🧾 Monthly Breakdown Details")
        st.dataframe(monthly_stats)
    else:
        st.info("No procurement data available.")
�:2%file:///c:/Users/choij/.gemini/app.py