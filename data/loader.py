"""
Data Loader - Carrega e processa o dataset IPS
"""

import pandas as pd
import streamlit as st
import os

# ============================================================================
# CAMINHOS
# ============================================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_FILE = os.path.join(SCRIPT_DIR, "ips24.csv")


# ============================================================================
# LOAD DATA
# ============================================================================
@st.cache_data
def load_data():
    """
    Carrega o dataset ips24.csv
    
    Returns:
        pd.DataFrame: Dataset com 5.570 municípios × ~75 colunas
    """
    try:
        df = pd.read_csv(DATA_FILE)
        return df
    except FileNotFoundError:
        st.error(f"❌ Arquivo não encontrado: {DATA_FILE}")
        return None


def get_data():
    """
    Wrapper para obter dados (com cache automático)
    
    Returns:
        pd.DataFrame: Dataset IPS
    """
    return load_data()
