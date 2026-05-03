"""
Dashboard Page
Combine multiple charts into an interactive dashboard
"""

import streamlit as st
from components.filters import FilterManager
import plotly.graph_objects as go

def show():
    st.title("📈 Interactive Dashboard")
    st.markdown("---")
    
    if st.session_state.data is None:
        st.warning("⚠️ Please upload data first in the Data Manager page")
        return
    
    if not st.session_state.get('charts'):
        st.info("ℹ️ No charts added yet. Go to Chart Builder to create and save charts.")
        return
    
    # Dashboard configuration
    with st.sidebar:
        st.subheader("🎛️ Dashboard Controls")
        
        # Dashboard name
        dashboard_name = st.text_input("Dashboard Name", st.session_state.get('dashboard_name', 'My Dashboard'))
        st.session_state.dashboard_name = dashboard_name
        
        # Global filters
        st.subheader("🌍 Global Filters")
        filter_manager = FilterManager(st.session_state.data)
        filters = filter_manager.create_global_filters()
        
        # Apply filters to all charts
        if filters:
            st.session_state.filters = filters
        
        # Layout options
        st.subheader("📐 Layout")
        columns_per_row = st.select_slider("Charts per row", options=[1, 2, 3, 4], value=2)
        
        # Refresh button
        if st.button("🔄 Refresh Dashboard", use_container_width=True):
            st.rerun()
    
    # Main dashboard area
    st.header(st.session_state.dashboard_name)
    
    # Apply filters to data
    filtered_data = st.session_state.data.copy()
    if st.session_state.filters:
        for col, value in st.session_state.filters.items():
            if value and col in filtered_data.columns:
                if isinstance(value, (list, tuple)):
                    filtered_data = filtered_data[filtered_data[col].isin(value)]
                elif isinstance(value, tuple) and len(value) == 2:
                    filtered_data = filtered_data[
                        (filtered_data[col] >= value[0]) & 
                        (filtered_data[col] <= value[1])
                    ]
    
    # Display charts in grid
    charts = st.session_state.charts
    
    # Create grid layout
    rows = [charts[i:i+columns_per_row] for i in range(0, len(charts), columns_per_row)]
    
    for row in rows:
        cols = st.columns(columns_per_row)
        for idx, chart in enumerate(row):
            with cols[idx]:
                with st.container():
                    st.subheader(chart['title'])
                    # Update chart with filtered data if needed
                    if filtered_data is not st.session_state.data:
                        # Recreate chart with filtered data
                        st.plotly_chart(chart['fig'], use_container_width=True)
                    else:
                        st.plotly_chart(chart['fig'], use_container_width=True)
                    
                    # Small remove button
                    if st.button("✖️", key=f"remove_dash_{charts.index(chart)}"):
                        st.session_state.charts.remove(chart)
                        st.rerun()
    
    # Dashboard summary
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Charts", len(charts))
    with col2:
        st.metric("Total Records", len(filtered_data))
    with col3:
        st.metric("Filtered Records", len(filtered_data))