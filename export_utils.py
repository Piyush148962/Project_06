"""
Export Utilities
Export charts and dashboards to various formats
"""

import streamlit as st
import pandas as pd
from io import BytesIO
import plotly.io as pio

class ExportUtils:
    """Handle exports to different formats"""
    
    @staticmethod
    def export_to_excel(df: pd.DataFrame, filename: str = "exported_data.xlsx"):
        """Export dataframe to Excel"""
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Data', index=False)
        
        return output.getvalue()
    
    @staticmethod
    def export_chart_as_png(fig, filename: str = "chart.png"):
        """Export Plotly chart as PNG"""
        img_bytes = pio.to_image(fig, format='png', width=1200, height=800)
        return img_bytes
    
    @staticmethod
    def export_chart_as_html(fig, filename: str = "chart.html"):
        """Export Plotly chart as interactive HTML"""
        html_str = pio.to_html(fig, include_plotlyjs='cdn', full_html=True)
        return html_str