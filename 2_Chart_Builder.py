"""
Chart Builder Page
Create and customize various chart types
"""

import streamlit as st
from components.chart_generator import ChartGenerator
import pandas as pd

def show():
    st.title("📊 Chart Builder")
    st.markdown("---")
    
    if st.session_state.data is None:
        st.warning("⚠️ Please upload data first in the Data Manager page")
        return
    
    # Chart configuration
    st.subheader("Chart Configuration")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Chart type selection
        chart_type = st.selectbox(
            "Select Chart Type",
            ["Bar Chart", "Pie Chart", "Line Chart", "Scatter Plot", 
             "Histogram", "Box Plot", "Heatmap", "Area Chart"]
        )
        
        # Column selections based on chart type
        numeric_cols = st.session_state.data.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = st.session_state.data.select_dtypes(include=['object']).columns.tolist()
        
        # Add date columns if any
        date_cols = st.session_state.data.select_dtypes(include=['datetime64']).columns.tolist()
        all_cols = st.session_state.data.columns.tolist()
        
        if chart_type == "Bar Chart":
            x_axis = st.selectbox("X-Axis (Categories)", categorical_cols + date_cols)
            y_axis = st.selectbox("Y-Axis (Values)", numeric_cols)
            color_by = st.selectbox("Color By (Optional)", ["None"] + categorical_cols)
            orientation = st.radio("Orientation", ["Vertical", "Horizontal"])
            barmode = st.selectbox("Bar Mode", ["Group", "Stack"])
            
        elif chart_type == "Pie Chart":
            names = st.selectbox("Labels", categorical_cols)
            values = st.selectbox("Values", numeric_cols)
            hole_size = st.slider("Donut Hole Size", 0.0, 0.8, 0.0)
            
        elif chart_type == "Line Chart":
            x_axis = st.selectbox("X-Axis (Time/Sequence)", date_cols + categorical_cols + numeric_cols)
            y_axis = st.selectbox("Y-Axis (Values)", numeric_cols)
            color_by = st.selectbox("Color By (Optional)", ["None"] + categorical_cols)
            show_markers = st.checkbox("Show Markers", True)
            
        elif chart_type == "Scatter Plot":
            x_axis = st.selectbox("X-Axis", numeric_cols)
            y_axis = st.selectbox("Y-Axis", numeric_cols)
            color_by = st.selectbox("Color By (Optional)", ["None"] + categorical_cols)
            size_by = st.selectbox("Size By (Optional)", ["None"] + numeric_cols)
            
        elif chart_type == "Histogram":
            column = st.selectbox("Column", numeric_cols)
            bins = st.slider("Number of Bins", 5, 100, 30)
            
        elif chart_type == "Box Plot":
            x_axis = st.selectbox("X-Axis (Categories)", categorical_cols)
            y_axis = st.selectbox("Y-Axis (Values)", numeric_cols)
            
        elif chart_type == "Heatmap":
            st.info("Heatmap will show correlation between numeric columns")
            
        elif chart_type == "Area Chart":
            x_axis = st.selectbox("X-Axis", date_cols + categorical_cols)
            y_axis = st.selectbox("Y-Axis", numeric_cols)
            color_by = st.selectbox("Color By", ["None"] + categorical_cols)
        
        # Chart title
        chart_title = st.text_input("Chart Title", f"{chart_type} Analysis")
        
        # Generate button
        generate = st.button("🎨 Generate Chart", type="primary", use_container_width=True)
    
    with col2:
        if generate:
            chart_gen = ChartGenerator(theme='light')
            
            # Prepare data (apply any filters if needed)
            df = st.session_state.data
            
            # Generate chart based on type
            if chart_type == "Bar Chart":
                fig = chart_gen.create_bar_chart(
                    df, x_axis, y_axis,
                    color_by if color_by != "None" else None,
                    chart_title,
                    'h' if orientation == "Horizontal" else 'v',
                    'stack' if barmode == "Stack" else 'group'
                )
                
            elif chart_type == "Pie Chart":
                fig = chart_gen.create_pie_chart(
                    df, names, values, chart_title, hole_size
                )
                
            elif chart_type == "Line Chart":
                fig = chart_gen.create_line_chart(
                    df, x_axis, y_axis,
                    color_by if color_by != "None" else None,
                    chart_title, show_markers
                )
                
            elif chart_type == "Scatter Plot":
                fig = chart_gen.create_scatter_plot(
                    df, x_axis, y_axis,
                    color_by if color_by != "None" else None,
                    size_by if size_by != "None" else None,
                    chart_title
                )
                
            elif chart_type == "Histogram":
                fig = chart_gen.create_histogram(
                    df, column, bins, chart_title
                )
                
            elif chart_type == "Box Plot":
                fig = chart_gen.create_box_plot(
                    df, x_axis, y_axis, chart_title
                )
                
            elif chart_type == "Heatmap":
                fig = chart_gen.create_heatmap(df, chart_title)
                
            elif chart_type == "Area Chart":
                fig = chart_gen.create_area_chart(
                    df, x_axis, y_axis,
                    color_by if color_by != "None" else None,
                    chart_title
                )
            
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                
                # Save chart to session state
                chart_info = {
                    'fig': fig,
                    'title': chart_title,
                    'type': chart_type
                }
                
                if 'charts' not in st.session_state:
                    st.session_state.charts = []
                
                if st.button("💾 Save Chart to Dashboard"):
                    st.session_state.charts.append(chart_info)
                    st.success(f"Chart '{chart_title}' saved to dashboard!")
    
    # Display saved charts
    if st.session_state.get('charts'):
        st.markdown("---")
        st.subheader("📌 Saved Charts")
        
        for i, chart in enumerate(st.session_state.charts):
            with st.expander(f"{chart['title']} ({chart['type']})"):
                st.plotly_chart(chart['fig'], use_container_width=True)
                if st.button(f"Remove", key=f"remove_{i}"):
                    st.session_state.charts.pop(i)
                    st.rerun()