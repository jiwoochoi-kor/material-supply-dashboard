Úimport streamlit as st
import pandas as pd
import plotly.express as px
import data_loader

st.set_page_config(page_title="Material Dashboard", page_icon="ğŸ“¦", layout="wide")

@st.cache_data
def load_all_data():
    return data_loader.load_data()

dfs = load_all_data()

if dfs['master'].empty:
    st.error("âŒ Master data not found or empty.")
    st.stop()

# SIDEBAR
st.sidebar.title("Filter")
categories = sorted(dfs['master']['category'].astype(str).unique())
selected_cats = st.sidebar.multiselect("Category", categories, default=categories)

# Filter Master
filtered_master = dfs['master'][dfs['master']['category'].isin(selected_cats)]
valid_skus = set(filtered_master['sku'])

tab1, tab2, tab3 = st.tabs(["ğŸš€ Operations", "ğŸ“‰ Analysis", "ğŸ“… Monthly Review"])

# TAB 1: OPERATIONAL BOARD
with tab1:
    st.markdown("### Real-time Status")
    col1, col2, col3 = st.columns(3)
    
    # Shortage
    shortage_df = data_loader.get_shortage_report({'master': filtered_master, 'stock': dfs['stock']})
    col1.metric("ğŸš¨ Shortage SKUs", len(shortage_df))
    
    # Incoming (Fake/Summary data cannot show this)
    col2.metric("ğŸš› Incoming Today", "N/A (Summary Data)")
    col3.metric("âš ï¸ Overdue", "N/A")
    
    st.markdown("#### âš ï¸ Shortage Alerts")
    if not shortage_df.empty:
        st.dataframe(shortage_df[['sku', 'item_name', 'current_qty', 'safety_stock', 'shortage_qty']])
    else:
        st.success("No shortages.")

# TAB 2: ANALYSIS
with tab2:
    st.markdown("### Lead Time Analysis")
    st.info("â„¹ï¸ Granular PO data (Lead Time) not available in 'procurement.xlsx' (Summary File).")

# TAB 3: MONTHLY REVIEW
with tab3:
    st.markdown("### ğŸ“… Monthly/Yearly Trends")
    
    df_p = dfs['procurement']
    if not df_p.empty:
        # Check if we have SKU data to filter
        if 'sku' in df_p.columns and (df_p['sku'] == 'UNKNOWN').all():
            st.warning("âš ï¸ Using Aggregate Data (No Category/SKU Filtering possible).")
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
È *cascade08ÈÉ*cascade08Éß *cascade08ßà*cascade08àö *cascade08ö÷*cascade08÷§ *cascade08§¨*cascade08¨Ñ *cascade08ÑÒ*cascade08ÒÔ *cascade08Ô×*cascade08×Û *cascade08ÛÜ*cascade08Üß *cascade08ßâ*cascade08âã *cascade08ãæ*cascade08æÇ *cascade08ÇÈ*cascade08ÈÉ *cascade08ÉÊ*cascade08Êö *cascade08ö÷*cascade08÷± *cascade08±±*cascade08± *cascade08±*cascade08±¹ *cascade08¹¿*cascade08¿Ğ *cascade08ĞÑ*cascade08Ñí *cascade08íï*cascade08ïı *cascade08ış*cascade08ş…	 *cascade08…	†	*cascade08†	­	 *cascade08­	®	*cascade08®	²	 *cascade08²	¼	*cascade08¼	½	 *cascade08½	Å	*cascade08Å	Æ	 *cascade08Æ	È	*cascade08È	ï	 *cascade08ï	ò	*cascade08ò	£ *cascade08£¤*cascade08¤¦ *cascade08¦«*cascade08«³ *cascade08³Â*cascade08ÂÃ *cascade08ÃÅ*cascade08ÅÇ *cascade08ÇÈ*cascade08ÈÉ *cascade08ÉË*cascade08ËÌ *cascade08ÌÎ*cascade08ÎÓ *cascade08ÓÖ*cascade08ÖÙ *cascade08ÙÛ*cascade08ÛŞ *cascade08Şà*cascade08àá *cascade08áä*cascade08äå *cascade08åæ*cascade08æê *cascade08êì*cascade08ìí *cascade08íğ*cascade08ğı *cascade08ı‚*cascade08‚„ *cascade08„†*cascade08†‡ *cascade08‡ˆ*cascade08ˆ‰ *cascade08‰*cascade08‘ *cascade08‘”*cascade08”™ *cascade08™š*cascade08š› *cascade08›*cascade08Ÿ *cascade08Ÿ¡*cascade08¡¢ *cascade08¢©*cascade08©ª *cascade08ª°*cascade08°² *cascade08²³*cascade08³µ *cascade08µ¶*cascade08¶¹ *cascade08¹¼*cascade08¼Â *cascade08ÂÅ*cascade08ÅÇ *cascade08ÇÈ*cascade08ÈÉ *cascade08ÉÒ*cascade08ÒÓ *cascade08Ó×*cascade08×Ø *cascade08ØÚ*cascade08ÚÛ *cascade08Ûİ*cascade08İß *cascade08ßá*cascade08áç *cascade08çé*cascade08éì *cascade08ìî*cascade08îõ *cascade08õ÷*cascade08÷û *cascade08ûı*cascade08ış *cascade08şÿ*cascade08ÿ„ *cascade08„…*cascade08…† *cascade08†*cascade08 *cascade08“*cascade08“¡ *cascade08¡£*cascade08£¤ *cascade08¤¥*cascade08¥º *cascade08º½*cascade08½¿ *cascade08¿À*cascade08ÀÁ *cascade08ÁÃ*cascade08ÃÉ *cascade08ÉÌ*cascade08ÌÏ *cascade08ÏĞ*cascade08ĞÒ *cascade08ÒÔ*cascade08ÔÕ *cascade08Õ×*cascade08×Ø *cascade08ØÙ*cascade08Ùå *cascade08åç*cascade08çè *cascade08èí*cascade08íñ *cascade08ñø*cascade08øú *cascade08úû*cascade08ûü *cascade08üı*cascade08ış *cascade08şÿ*cascade08ÿƒ *cascade08ƒ*cascade08’ *cascade08’›*cascade08›œ *cascade08œ*cascade08  *cascade08 ¢*cascade08¢´ *cascade08´µ*cascade08µ· *cascade08·¸*cascade08¸¹ *cascade08¹º*cascade08º» *cascade08»Ã*cascade08ÃÄ *cascade08ÄÅ*cascade08ÅÈ *cascade08ÈÉ*cascade08ÉÊ *cascade08ÊÍ*cascade08ÍÏ *cascade08ÏĞ*cascade08ĞÑ *cascade08ÑÒ*cascade08ÒÔ *cascade08ÔÖ*cascade08Ö× *cascade08×Ø*cascade08ØÙ *cascade08ÙÜ*cascade08Üİ *cascade08İŞ*cascade08Şß *cascade08ßà*cascade08àã *cascade08ãä*cascade08äå *cascade08åé*cascade08éê *cascade08êì*cascade08ìí *cascade08íî*cascade08îò *cascade08òó*cascade08óô *cascade08ôõ*cascade08õù *cascade08ùú*cascade08úş *cascade08şÿ*cascade08ÿ *cascade08‘*cascade08‘• *cascade08•–*cascade08–— *cascade08—˜*cascade08˜™ *cascade08™š*cascade08š› *cascade08›*cascade08 *cascade08Ÿ*cascade08Ÿ¼ *cascade08¼¿*cascade08¿Ç *cascade08ÇÉ*cascade08ÉÊ *cascade08ÊË*cascade08ËÍ *cascade08ÍÎ*cascade08Îâ *cascade08âã*cascade08ãí *cascade08íî*cascade08îò *cascade08òó*cascade08ó¬ *cascade08¬­*cascade08­® *cascade08®¯*cascade08¯° *cascade08°³*cascade08³· *cascade08·¸*cascade08¸¹ *cascade08¹¼*cascade08¼Ë *cascade08ËÌ*cascade08ÌÍ *cascade08ÍÎ*cascade08ÎĞ *cascade08ĞÑ*cascade08ÑÒ *cascade08ÒÔ*cascade08ÔÖ *cascade08Ö×*cascade08×Ø *cascade08ØÙ*cascade08Ùé *cascade08éê*cascade08êë *cascade08ëí*cascade08íğ *cascade08ğñ*cascade08ñó *cascade08óô*cascade08ôõ *cascade08õö*cascade08ö÷ *cascade08÷ù*cascade08ùû *cascade08ûş*cascade08şÿ *cascade08ÿ€*cascade08€ *cascade08‚*cascade08‚ƒ *cascade08ƒ†*cascade08†‡ *cascade08‡ˆ*cascade08ˆš *cascade08š¡*cascade08¡£ *cascade08£¥*cascade08¥¦ *cascade08¦¨*cascade08¨© *cascade08©¬*cascade08¬· *cascade08·¸*cascade08¸» *cascade08»½*cascade08½¾ *cascade08¾Á*cascade08ÁÑ *cascade08ÑÔ*cascade08ÔÕ *cascade08ÕØ*cascade08Øİ *cascade08İá*cascade08áç *cascade08çí*cascade08í‚ *cascade08‚ƒ*cascade08ƒ– *cascade08–˜*cascade08˜™ *cascade08™›*cascade08›œ *cascade08œŸ*cascade08Ÿ¢ *cascade08¢¤*cascade08¤¥ *cascade08¥¦*cascade08¦¶ *cascade08¶¹*cascade08¹È *cascade08ÈÓ*cascade08ÓÔ *cascade08Ôİ*cascade08İŞ *cascade08Şè*cascade08èë *cascade08ëî*cascade08îï *cascade08ïğ*cascade08ğñ *cascade08ñô*cascade08ôõ *cascade08õ÷*cascade08÷ú *cascade08úû*cascade08ûü *cascade08ü‚*cascade08‚› *cascade08›Ÿ*cascade08ŸÃ *cascade08ÃÅ*cascade08ÅÆ *cascade08ÆÌ*cascade08ÌØ *cascade08ØÚ*cascade08ÚÛ *cascade08ÛÜ*cascade08Üğ *cascade08ğò*cascade08òó *cascade08óô*cascade08ôõ *cascade08õö*cascade08ö÷ *cascade08÷ù*cascade08ùú *cascade08úû*cascade08ûü *cascade08üş*cascade08şÿ *cascade08ÿ€*cascade08€Í *cascade08ÍÎ*cascade08ÎÏ *cascade08ÏÒ*cascade08ÒÓ *cascade08ÓÖ*cascade08Ö× *cascade08×ß*cascade08ßã *cascade08ãç*cascade08çê *cascade08êì*cascade08ìî *cascade08îò*cascade08òı *cascade08ı†*cascade08†Š *cascade08Š‹*cascade08‹Œ *cascade08Œ*cascade08 *cascade08“*cascade08“• *cascade08•œ*cascade08œĞ *cascade08ĞÑ*cascade08ÑÒ *cascade08ÒÓ*cascade08ÓÔ *cascade08ÔÕ*cascade08ÕÚ *cascade082%file:///C:/Users/choij/.gemini/app.py