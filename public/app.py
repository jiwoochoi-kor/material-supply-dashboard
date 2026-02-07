import streamlit as st
import pandas as pd
import plotly.express as px
import data_loader

st.set_page_config(page_title="Material Dashboard", page_icon="📦", layout="wide")

@st.cache_data
def load_all_data():
    return data_loader.load_data()

dfs = load_all_data()

if dfs['master'].empty:
    st.error("❌ Master data not found or empty.")
    st.stop()

# SIDEBAR
st.sidebar.title("Filter")
categories = sorted(dfs['master']['category'].astype(str).unique())
selected_cats = st.sidebar.multiselect("Category", categories, default=categories)

# Filter Master
filtered_master = dfs['master'][dfs['master']['category'].isin(selected_cats)]
valid_skus = set(filtered_master['sku'])

tab1, tab2, tab3 = st.tabs(["🚀 Operations", "📉 Analysis", "📅 Monthly Review"])

# TAB 1: OPERATIONAL BOARD
with tab1:
    st.markdown("### Real-time Status")
    col1, col2, col3 = st.columns(3)
    
    # Shortage
    shortage_df = data_loader.get_shortage_report({'master': filtered_master, 'stock': dfs['stock']})
    col1.metric("🚨 Shortage SKUs", len(shortage_df))
    
    # Incoming (Fake/Summary data cannot show this)
    col2.metric("🚛 Incoming Today", "N/A (Summary Data)")
    col3.metric("⚠️ Overdue", "N/A")
    
    st.markdown("#### ⚠️ Shortage Alerts")
    if not shortage_df.empty:
        st.dataframe(shortage_df[['sku', 'item_name', 'current_qty', 'safety_stock', 'shortage_qty']])
    else:
        st.success("No shortages.")

# TAB 2: ANALYSIS
with tab2:
    st.markdown("### Lead Time Analysis")
    st.info("ℹ️ Granular PO data (Lead Time) not available in 'procurement.xlsx' (Summary File).")

# TAB 3: MONTHLY REVIEW
with tab3:
    st.markdown("### 📅 Monthly/Yearly Trends")
    
    df_p = dfs['procurement']
    if not df_p.empty:
        # Check if we have SKU data to filter
        if 'sku' in df_p.columns and (df_p['sku'] == 'UNKNOWN').all():
            st.warning("⚠️ Using Aggregate Data (No Category/SKU Filtering possible).")
            display_df = df_p
        else:
            # Filter if possible
            display_df = df_p[df_p['sku'].isin(valid_skus)]
            
        if not display_df.empty:
            # Group by Year
            if 'year' in display_df.columns:
                group_col = 'year'
            else:
                display_df['year'] = display_df['due_date'].dt.year
                group_col = 'year'
                
            stats = display_df.groupby(group_col)['total_amount'].sum().reset_index()
            
            fig = px.bar(stats, x=group_col, y='total_amount', title="Purchase Amount by Year")
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(stats)
        else:
            st.info("No data after filtering.")
    else:
        st.info("No procurement data loaded.")
