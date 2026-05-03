"""
Chart Generation Module
Creates various interactive charts using Plotly
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import streamlit as st

class ChartGenerator:
    """Generate various types of charts"""
    
    def __init__(self, theme='light'):
        self.theme = theme
        self.color_palette = px.colors.qualitative.Plotly
    
    def create_bar_chart(self, df: pd.DataFrame, x: str, y: str, 
                         color: str = None, title: str = "Bar Chart",
                         orientation: str = 'v', barmode: str = 'group'):
        """Create bar chart"""
        try:
            if orientation == 'h':
                fig = px.bar(df, y=x, x=y, color=color, title=title,
                            orientation='h', color_discrete_sequence=self.color_palette)
            else:
                fig = px.bar(df, x=x, y=y, color=color, title=title,
                            barmode=barmode, color_discrete_sequence=self.color_palette)
            
            fig.update_layout(
                showlegend=True,
                height=500,
                hovermode='closest',
                plot_bgcolor='rgba(0,0,0,0)' if self.theme == 'light' else 'white',
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            return fig
        except Exception as e:
            st.error(f"Error creating bar chart: {str(e)}")
            return None
    
    def create_pie_chart(self, df: pd.DataFrame, names: str, values: str,
                        title: str = "Pie Chart", hole: float = 0):
        """Create pie/donut chart"""
        try:
            if hole > 0:
                fig = px.pie(df, names=names, values=values, title=title,
                            hole=hole, color_discrete_sequence=self.color_palette)
            else:
                fig = px.pie(df, names=names, values=values, title=title,
                            color_discrete_sequence=self.color_palette)
            
            fig.update_traces(textposition='inside', textinfo='percent+label')
            fig.update_layout(height=500)
            
            return fig
        except Exception as e:
            st.error(f"Error creating pie chart: {str(e)}")
            return None
    
    def create_line_chart(self, df: pd.DataFrame, x: str, y: str,
                         color: str = None, title: str = "Line Chart",
                         markers: bool = True):
        """Create line chart for trends"""
        try:
            fig = px.line(df, x=x, y=y, color=color, title=title,
                         markers=markers, color_discrete_sequence=self.color_palette)
            
            fig.update_layout(
                height=500,
                hovermode='x unified',
                plot_bgcolor='rgba(0,0,0,0)' if self.theme == 'light' else 'white'
            )
            
            return fig
        except Exception as e:
            st.error(f"Error creating line chart: {str(e)}")
            return None
    
    def create_scatter_plot(self, df: pd.DataFrame, x: str, y: str,
                           color: str = None, size: str = None,
                           title: str = "Scatter Plot"):
        """Create scatter plot"""
        try:
            fig = px.scatter(df, x=x, y=y, color=color, size=size,
                           title=title, color_discrete_sequence=self.color_palette,
                           trendline="ols" if len(df) > 1 else None)
            
            fig.update_layout(height=500)
            return fig
        except Exception as e:
            st.error(f"Error creating scatter plot: {str(e)}")
            return None
    
    def create_histogram(self, df: pd.DataFrame, column: str,
                        bins: int = 30, title: str = "Histogram"):
        """Create histogram for distribution"""
        try:
            fig = px.histogram(df, x=column, nbins=bins, title=title,
                             color_discrete_sequence=self.color_palette,
                             marginal='box')
            
            fig.update_layout(height=500)
            return fig
        except Exception as e:
            st.error(f"Error creating histogram: {str(e)}")
            return None
    
    def create_box_plot(self, df: pd.DataFrame, x: str, y: str,
                       title: str = "Box Plot"):
        """Create box plot"""
        try:
            fig = px.box(df, x=x, y=y, title=title,
                        color_discrete_sequence=self.color_palette,
                        points="all")
            
            fig.update_layout(height=500)
            return fig
        except Exception as e:
            st.error(f"Error creating box plot: {str(e)}")
            return None
    
    def create_heatmap(self, df: pd.DataFrame, title: str = "Heatmap"):
        """Create correlation heatmap"""
        try:
            # Calculate correlation matrix
            numeric_df = df.select_dtypes(include=['number'])
            if numeric_df.empty:
                st.warning("No numeric columns for correlation heatmap")
                return None
            
            corr_matrix = numeric_df.corr()
            
            fig = px.imshow(corr_matrix, text_auto=True, aspect="auto",
                          title=title, color_continuous_scale='RdBu')
            
            fig.update_layout(height=600)
            return fig
        except Exception as e:
            st.error(f"Error creating heatmap: {str(e)}")
            return None
    
    def create_area_chart(self, df: pd.DataFrame, x: str, y: str,
                         color: str = None, title: str = "Area Chart"):
        """Create area chart"""
        try:
            fig = px.area(df, x=x, y=y, color=color, title=title,
                         groupnorm='percent', color_discrete_sequence=self.color_palette)
            
            fig.update_layout(height=500)
            return fig
        except Exception as e:
            st.error(f"Error creating area chart: {str(e)}")
            return None
    
    def create_dashboard_summary(self, df: pd.DataFrame):
        """Create summary dashboard with multiple charts"""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Key Metrics', 'Distribution', 'Trend', 'Correlation'),
            specs=[[{'type': 'indicator'}, {'type': 'histogram'}],
                   [{'type': 'scatter'}, {'type': 'heatmap'}]]
        )
        
        # Add key metrics
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            main_metric = df[numeric_cols[0]].mean()
            fig.add_trace(
                go.Indicator(mode="number", value=main_metric,
                           title={"text": f"Avg {numeric_cols[0]}"}),
                row=1, col=1
            )
        
        return fig