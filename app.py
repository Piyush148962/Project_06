"""
Main Application Entry Point
Analytics Dashboard - Tableau-like functionality with Excel integration
"""

import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu
import os
from dotenv import load_dotenv
import warnings
warnings.filterwarnings('ignore')

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Analytics Dashboard Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    with open('assets/style.css', 'r') as f:
        css = f.read()
        st.markdown(f'<style>{css}</style>', unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    """Initialize all session state variables"""
    if 'data' not in st.session_state:
        st.session_state.data = None
    if 'processed_data' not in st.session_state:
        st.session_state.processed_data = None
    if 'charts' not in st.session_state:
        st.session_state.charts = []
    if 'filters' not in st.session_state:
        st.session_state.filters = {}
    if 'dashboard_name' not in st.session_state:
        st.session_state.dashboard_name = "My Dashboard"
    if 'theme' not in st.session_state:
        st.session_state.theme = "light"

# Main navigation
def main_navigation():
    """Create main navigation menu"""
    with st.sidebar:
        st.image("assets/logo.png", use_column_width=True)
        st.markdown("---")
        
        selected = option_menu(
            menu_title="Navigation",
            options=["Data Manager", "Chart Builder", "Dashboard", "Export"],
            icons=["database", "bar-chart", "grid", "download"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#fafafa"},
                "icon": {"color": "#1f77b4", "font-size": "20px"},
                "nav-link": {"font-size": "16px", "text-align": "left", "margin": "0px"},
                "nav-link-selected": {"background-color": "#1f77b4"},
            }
        )
        
        st.markdown("---")
        
        # Show data info if loaded
        if st.session_state.data is not None:
            st.success(f"✅ Data Loaded: {st.session_state.data.shape[0]} rows, {st.session_state.data.shape[1]} cols")
        
        return selected

# Main app
def main():
    """Main application controller"""
    
    # Initialize
    init_session_state()
    load_css()
    
    # Navigation
    selected = main_navigation()
    
    # Page routing
    if selected == "Data Manager":
        from pages import Data_Explorer
        Data_Explorer.show()
    elif selected == "Chart Builder":
        from pages import Chart_Builder
        Chart_Builder.show()
    elif selected == "Dashboard":
        from pages import Dashboard
        Dashboard.show()
    elif selected == "Export":
        from pages import Export
        Export.show()

if __name__ == "__main__":
    main()