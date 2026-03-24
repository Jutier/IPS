"""
App Principal - Dashboard IPS
Entry point do Streamlit - Redireciona para Dashboard automaticamente
"""

import streamlit as st
from config import PAGE_CONFIG, COLORS

# ============================================================================
# PAGE CONFIG - Dashboard como página inicial
# ============================================================================
st.set_page_config(
    page_title="Dashboard - IPS Brasil",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================================
# SIDEBAR - NAVEGAÇÃO VERTICAL COM ESTILO
# ============================================================================
with st.sidebar:
    # Header da sidebar com estilo
    st.markdown(f"""
    <div style='text-align: center; padding: 20px 0; border-bottom: 2px solid {COLORS["dark_green"]}; margin-bottom: 30px;'>
    <h2 style='margin: 0; color: {COLORS["dark_green"]}; font-size: 1.8rem;'>📊 IPS Brasil</h2>
    <p style='margin: 5px 0 0 0; color: {COLORS["dark_gray"]}; font-size: 0.85rem;'>Índice de Progresso Social</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Navegação")
    
    # Links para as páginas (sem emoji duplicado)
    st.page_link("pages/dashboard.py", label="Visão Geral", icon="📊")
    st.page_link("pages/analysis.py", label="Análise", icon="📈")
    st.page_link("pages/random_forest.py", label="Random Forest", icon="🌲")
    
    st.markdown("---")

# ============================================================================
# PÁGINA INICIAL = DASHBOARD
# ============================================================================
# Redirecionar automaticamente para Dashboard
st.switch_page("pages/dashboard.py")

