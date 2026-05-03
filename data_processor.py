"""
Data Processing and Transformation Module
Aggregations, filtering, pivot tables, calculated fields
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any
import streamlit as st

class DataProcessor:
    """Handle all data transformation operations"""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.original_df = df.copy()
    
    def apply_filters(self, filters: Dict) -> pd.DataFrame:
        """Apply multiple filters to dataframe"""
        filtered_df = self.df.copy()
        
        for column, filter_value in filters.items():
            if filter_value and column in filtered_df.columns:
                if isinstance(filter_value, (list, tuple)):
                    filtered_df = filtered_df[filtered_df[column].isin(filter_value)]
                elif isinstance(filter_value, (int, float)):
                    filtered_df = filtered_df[filtered_df[column] == filter_value]
                elif isinstance(filter_value, tuple) and len(filter_value) == 2:
                    # Range filter
                    filtered_df = filtered_df[
                        (filtered_df[column] >= filter_value[0]) & 
                        (filtered_df[column] <= filter_value[1])
                    ]
        
        return filtered_df
    
    def aggregate_data(self, group_by: List[str], agg_col: str, agg_func: str) -> pd.DataFrame:
        """Perform data aggregation"""
        if not group_by or not agg_col:
            return self.df
        
        agg_dict = {agg_col: agg_func}
        aggregated = self.df.groupby(group_by).agg(agg_dict).reset_index()
        return aggregated
    
    def create_pivot_table(self, rows: List[str], cols: List[str], 
                          values: str, agg_func: str = 'sum') -> pd.DataFrame:
        """Create pivot table"""
        try:
            pivot = pd.pivot_table(
                self.df,
                values=values,
                index=rows if rows else None,
                columns=cols if cols else None,
                aggfunc=agg_func,
                fill_value=0
            )
            return pivot
        except Exception as e:
            st.error(f"Error creating pivot table: {str(e)}")
            return pd.DataFrame()
    
    def add_calculated_column(self, name: str, formula: str) -> bool:
        """Add calculated column based on formula"""
        try:
            # Safe evaluation of formula
            allowed_ops = ['+', '-', '*', '/', '**', '(', ')']
            # Simple implementation - in production, use a proper expression evaluator
            self.df[name] = eval(formula)
            return True
        except Exception as e:
            st.error(f"Error in formula: {str(e)}")
            return False
    
    def get_column_stats(self, column: str) -> Dict:
        """Get statistical summary for a column"""
        if column not in self.df.columns:
            return {}
        
        col_data = self.df[column].dropna()
        
        if pd.api.types.is_numeric_dtype(col_data):
            stats = {
                'mean': col_data.mean(),
                'median': col_data.median(),
                'std': col_data.std(),
                'min': col_data.min(),
                'max': col_data.max(),
                'q1': col_data.quantile(0.25),
                'q3': col_data.quantile(0.75),
                'iqr': col_data.quantile(0.75) - col_data.quantile(0.25),
                'skewness': col_data.skew(),
                'kurtosis': col_data.kurtosis()
            }
        else:
            stats = {
                'unique_values': col_data.nunique(),
                'most_frequent': col_data.mode().iloc[0] if not col_data.mode().empty else None,
                'frequency': col_data.value_counts().iloc[0] if not col_data.empty else 0
            }
        
        return stats
    
    def sort_data(self, column: str, ascending: bool = True) -> pd.DataFrame:
        """Sort dataframe by column"""
        return self.df.sort_values(by=column, ascending=ascending)
    
    def sample_data(self, n: int = 100) -> pd.DataFrame:
        """Get random sample of data"""
        return self.df.sample(min(n, len(self.df)))
    
    def reset(self):
        """Reset to original data"""
        self.df = self.original_df.copy()