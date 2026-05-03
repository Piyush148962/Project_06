"""
Filter Management Module
Create interactive filters for dashboard
"""

import streamlit as st
import pandas as pd

class FilterManager:
    """Manage dashboard filters"""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df
    
    def create_global_filters(self):
        """Create global filter controls"""
        filters = {}
        
        # Get columns suitable for filtering
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        numeric_cols = self.df.select_dtypes(include=['number']).columns
        date_cols = self.df.select_dtypes(include=['datetime64']).columns
        
        # Categorical filters (multi-select)
        for col in categorical_cols[:5]:  # Limit to 5 filters
            unique_vals = self.df[col].dropna().unique().tolist()
            if len(unique_vals) <= 20:  # Only show if reasonable number of options
                selected = st.multiselect(
                    f"Filter by {col}",
                    options=unique_vals,
                    key=f"filter_{col}"
                )
                if selected:
                    filters[col] = selected
        
        # Numeric range filters
        for col in numeric_cols[:3]:  # Limit to 3 numeric filters
            min_val = float(self.df[col].min())
            max_val = float(self.df[col].max())
            
            range_val = st.slider(
                f"Range for {col}",
                min_value=min_val,
                max_value=max_val,
                value=(min_val, max_val),
                key=f"range_{col}"
            )
            if range_val != (min_val, max_val):
                filters[col] = range_val
        
        return filters