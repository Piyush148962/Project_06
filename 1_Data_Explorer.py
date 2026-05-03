"""
Data Explorer Page
Upload, preview, clean, and explore data
"""

import streamlit as st
import pandas as pd
from components.data_loader import DataLoader
from components.data_processor import DataProcessor

def show():
    st.title("📁 Data Manager")
    st.markdown("---")
    
    # File upload section
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Upload Data")
        uploaded_file = st.file_uploader(
            "Choose Excel or CSV file",
            type=['xlsx', 'xls', 'csv'],
            help="Upload your data file to begin analysis"
        )
        
        if uploaded_file is not None:
            # Load data
            loader = DataLoader()
            
            if uploaded_file.name.endswith('.csv'):
                df = loader.load_csv(uploaded_file)
            else:
                df = loader.load_excel(uploaded_file)
            
            if df is not None:
                # Validate data
                is_valid, message = loader.validate_data(df)
                if is_valid:
                    st.session_state.data = df
                    st.success(f"✅ Data loaded successfully! {message}")
                else:
                    st.warning(f"⚠️ Data issues found: {message}")
                    if st.button("Auto-clean data"):
                        df = loader.clean_data(df)
                        st.session_state.data = df
                        st.success("Data cleaned successfully!")
    
    # Data preview and info
    with col2:
        if st.session_state.data is not None:
            st.subheader("Data Overview")
            
            # Tabs for different views
            tab1, tab2, tab3, tab4 = st.tabs(["Preview", "Summary", "Columns", "Statistics"])
            
            with tab1:
                st.dataframe(st.session_state.data.head(100), use_container_width=True)
                
                # Row selection
                row_count = st.slider("Rows to display", 5, 500, 100)
                st.dataframe(st.session_state.data.head(row_count))
            
            with tab2:
                loader = DataLoader()
                summary = loader.get_data_summary(st.session_state.data)
                
                col_a, col_b, col_c, col_d = st.columns(4)
                with col_a:
                    st.metric("Total Rows", summary['rows'])
                with col_b:
                    st.metric("Total Columns", summary['columns'])
                with col_c:
                    st.metric("Missing Values", summary['missing_values'])
                with col_d:
                    st.metric("Memory Usage", f"{summary['memory_usage']:.2f} MB")
                
                st.markdown("---")
                st.write("**Column Types:**")
                for dtype, count in summary['column_types'].items():
                    st.write(f"- {dtype}: {count} columns")
            
            with tab3:
                st.write("**Column Details:**")
                column_info = pd.DataFrame({
                    'Column Name': st.session_state.data.columns,
                    'Data Type': st.session_state.data.dtypes.values,
                    'Non-Null Count': st.session_state.data.count().values,
                    'Null Count': st.session_state.data.isnull().sum().values,
                    'Unique Values': [st.session_state.data[col].nunique() for col in st.session_state.data.columns]
                })
                st.dataframe(column_info, use_container_width=True)
            
            with tab4:
                st.write("**Descriptive Statistics:**")
                numeric_cols = st.session_state.data.select_dtypes(include=['number']).columns
                if len(numeric_cols) > 0:
                    st.dataframe(st.session_state.data[numeric_cols].describe(), use_container_width=True)
                else:
                    st.info("No numeric columns found for statistics")
    
    # Data cleaning and transformation
    if st.session_state.data is not None:
        st.markdown("---")
        st.subheader("🛠️ Data Processing")
        
        with st.expander("Data Transformation Options"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("Remove Duplicates"):
                    before = len(st.session_state.data)
                    st.session_state.data = st.session_state.data.drop_duplicates()
                    after = len(st.session_state.data)
                    st.success(f"Removed {before - after} duplicate rows")
                    st.rerun()
            
            with col2:
                if st.button("Fill Missing Values"):
                    loader = DataLoader()
                    st.session_state.data = loader.clean_data(st.session_state.data)
                    st.success("Missing values filled")
                    st.rerun()
            
            with col3:
                if st.button("Reset Data"):
                    st.session_state.data = st.session_state.original_data if 'original_data' in st.session_state else st.session_state.data
                    st.success("Data reset")
                    st.rerun()