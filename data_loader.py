"""
Data Loading and Validation Module
Handles Excel, CSV, and other data sources
"""

import pandas as pd
import streamlit as st
import os
from typing import Tuple, Optional
import hashlib

class DataLoader:
    """Handle data loading from various sources"""
    
    @staticmethod
    def load_excel(file) -> Optional[pd.DataFrame]:
        """Load Excel file with multiple sheet support"""
        try:
            # Read all sheets
            excel_file = pd.ExcelFile(file)
            sheets = excel_file.sheet_names
            
            if len(sheets) > 1:
                # If multiple sheets, let user choose
                selected_sheet = st.selectbox("Select Sheet", sheets)
                df = pd.read_excel(file, sheet_name=selected_sheet, engine='openpyxl')
            else:
                df = pd.read_excel(file, engine='openpyxl')
            
            return df
        except Exception as e:
            st.error(f"Error loading Excel file: {str(e)}")
            return None
    
    @staticmethod
    def load_csv(file) -> Optional[pd.DataFrame]:
        """Load CSV file with encoding detection"""
        try:
            # Try different encodings
            encodings = ['utf-8', 'latin1', 'iso-8859-1', 'cp1252']
            for encoding in encodings:
                try:
                    df = pd.read_csv(file, encoding=encoding)
                    return df
                except UnicodeDecodeError:
                    continue
            st.error("Could not read CSV file with any encoding")
            return None
        except Exception as e:
            st.error(f"Error loading CSV file: {str(e)}")
            return None
    
    @staticmethod
    def validate_data(df: pd.DataFrame) -> Tuple[bool, str]:
        """Validate data quality"""
        issues = []
        
        # Check for empty dataframe
        if df.empty:
            return False, "DataFrame is empty"
        
        # Check for missing values
        missing_pct = (df.isnull().sum().sum() / (df.shape[0] * df.shape[1])) * 100
        if missing_pct > 20:
            issues.append(f"High missing values: {missing_pct:.1f}%")
        
        # Check for duplicate rows
        duplicates = df.duplicated().sum()
        if duplicates > 0:
            issues.append(f"Found {duplicates} duplicate rows")
        
        # Check column names
        if df.columns.duplicated().any():
            issues.append("Duplicate column names found")
        
        if issues:
            return False, "; ".join(issues)
        return True, "Data validation passed"
    
    @staticmethod
    def get_data_summary(df: pd.DataFrame) -> dict:
        """Generate comprehensive data summary"""
        summary = {
            'rows': df.shape[0],
            'columns': df.shape[1],
            'missing_values': df.isnull().sum().sum(),
            'duplicates': df.duplicated().sum(),
            'memory_usage': df.memory_usage(deep=True).sum() / 1024**2,  # MB
            'column_types': df.dtypes.value_counts().to_dict(),
            'numeric_columns': df.select_dtypes(include=['number']).columns.tolist(),
            'categorical_columns': df.select_dtypes(include=['object']).columns.tolist(),
            'date_columns': df.select_dtypes(include=['datetime64']).columns.tolist()
        }
        return summary
    
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        """Auto-clean data"""
        df_clean = df.copy()
        
        # Remove completely empty rows/columns
        df_clean = df_clean.dropna(how='all')
        df_clean = df_clean.dropna(axis=1, how='all')
        
        # Convert date columns
        for col in df_clean.columns:
            if df_clean[col].dtype == 'object':
                try:
                    df_clean[col] = pd.to_datetime(df_clean[col])
                except:
                    pass
        
        # Fill numeric missing values with median
        numeric_cols = df_clean.select_dtypes(include=['number']).columns
        for col in numeric_cols:
            df_clean[col].fillna(df_clean[col].median(), inplace=True)
        
        # Fill categorical missing values with mode
        categorical_cols = df_clean.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if not df_clean[col].mode().empty:
                df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
        
        return df_clean