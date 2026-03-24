"""
Página Random Forest - Modelo de Aprendizado (Placeholder)
Será implementada em uma próxima fase
"""

import streamlit as st
from config import COLORS, TARGET_COLUMN
from data.loader import get_data

st.set_page_config(page_title="Random Forest - IPS Brasil", layout="wide", initial_sidebar_state="expanded")

# ============================================================================
# LOAD DATA
# ============================================================================
df = get_data()

if df is None:
    st.error("❌ Não foi possível carregar os dados.")
    st.stop()

# ============================================================================
# SIDEBAR - NAVEGAÇÃO (garantir que fica visível)
# ============================================================================
with st.sidebar:
    st.markdown(f"""
    <div style='text-align: center; padding: 20px 0; border-bottom: 2px solid {COLORS["dark_green"]}; margin-bottom: 30px;'>
    <h2 style='margin: 0; color: {COLORS["dark_green"]}; font-size: 1.8rem;'>📊 IPS Brasil</h2>
    <p style='margin: 5px 0 0 0; color: {COLORS["dark_gray"]}; font-size: 0.85rem;'>Índice de Progresso Social</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Navegação")
    
    st.page_link("pages/dashboard.py", label="Visão Geral", icon="📊")
    st.page_link("pages/analysis.py", label="Análise", icon="📈")
    st.page_link("pages/random_forest.py", label="Random Forest", icon="🌲")
    
    st.markdown("---")
    st.markdown("### Filtros")
    
    # Filtro de Estado
    available_states = ["Todos"] + sorted(df["UF"].unique().tolist())
    selected_state = st.selectbox("Filtrar por Estado", options=available_states, key="state_filter_rf")

# ============================================================================
# APPLY STATE FILTER
# ============================================================================
selected_state = st.session_state.get("state_filter_rf", "Todos")
if selected_state == "Todos":
    filtered_df = df.copy()
else:
    filtered_df = df[df["UF"] == selected_state].copy()

# ============================================================================
# ESTATÍSTICAS NA SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("---")
    st.markdown("### Estatísticas do Filtro")
    
    # Linha 1: Municípios e IPS Médio
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Municípios", f"{len(filtered_df):,}")
    with col2:
        st.metric("IPS Médio", f"{filtered_df[TARGET_COLUMN].mean():,.1f}")
    
    # Linha 2: IPS Máximo e Mínimo
    col3, col4 = st.columns(2)
    with col3:
        st.metric("IPS Máximo", f"{filtered_df[TARGET_COLUMN].max():,.1f}")
    with col4:
        st.metric("IPS Mínimo", f"{filtered_df[TARGET_COLUMN].min():,.1f}")

# ============================================================================
# CONTEÚDO
# ============================================================================
st.title("🌲 Modelo Random Forest")

st.info("⏳ Página em desenvolvimento...", icon="⏳")

st.write("""
Esta página conterá análise de um modelo Random Forest para:
- Predição do IPS com base em indicadores
- Importância de variáveis
- Análise de features

Será implementada em uma próxima fase do projeto.
""")

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown(
    f"""
    <div style='text-align: center; color: {COLORS['dark_gray']}; font-size: 0.85rem;'>
    IPS • Ricardo Gava Rodrigues Junior - UFRGS • v0.1
    </div>
    """,
    unsafe_allow_html=True,
)
