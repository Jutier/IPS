"""
Página Analysis - Análise Exploratória Interativa
Com filtros globais e 3 abas: Scatter Plot X vs Y, Análise com Filtro de Percentil e Correlações
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
from config import COLORS, DIMENSION_COLORS, IPS_PILLARS, TARGET_COLUMN
from data.loader import get_data

st.set_page_config(page_title="Análise - IPS Brasil", layout="wide", initial_sidebar_state="expanded")

# ============================================================================
# LOAD DATA
# ============================================================================
df = get_data()

if df is None:
    st.error("❌ Não foi possível carregar os dados.")
    st.stop()

# ============================================================================
# SIDEBAR - NAVEGAÇÃO & FILTROS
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
    selected_state = st.selectbox("Filtrar por Estado", options=available_states, key="state_filter_analysis")

# ============================================================================
# APPLY STATE FILTER
# ============================================================================
selected_state = st.session_state.get("state_filter_analysis", "Todos")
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
# PAGE HEADER
# ============================================================================
st.title("📈 Análise Exploratória")
st.markdown(f"Analisando dados de **{len(filtered_df):,} municípios**")

# ============================================================================
# GET NUMERIC COLUMNS FOR ANALYSIS (EXCLUIR Código IBGE)
# ============================================================================
numeric_cols = [col for col in filtered_df.select_dtypes(include=[np.number]).columns.tolist() if col != "Código IBGE"]

# ============================================================================
# TABS
# ============================================================================
tab1, tab2, tab3, tab4 = st.tabs(["📊 Scatter Plot (X vs Y)", "🎯 Análise por Percentil", "🔗 Correlações por Dimensão", "🔗 Correlações Customizadas"])

# ============================================================================
# ABA 1: SCATTER PLOT X vs Y
# ============================================================================
with tab1:
    st.header("Scatter Plot X vs Y")
    st.markdown("Selecione as variáveis para visualizar a relação entre elas.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        var_x = st.selectbox("Variável X (Horizontal)", options=numeric_cols, index=6, key="var_x")
    
    with col2:
        var_y = st.selectbox("Variável Y (Vertical)", options=numeric_cols, index=0, key="var_y")
    
    # Criar scatter plot
    if var_x and var_y and var_x != var_y:
        fig = px.scatter(
            filtered_df,
            x=var_x,
            y=var_y,
            hover_data=["Município", "UF", TARGET_COLUMN],
            title=f"{var_y} vs {var_x}",
            labels={var_x: var_x, var_y: var_y},
            color=TARGET_COLUMN,
            color_continuous_scale="Viridis",
            size=TARGET_COLUMN if TARGET_COLUMN in filtered_df.columns else None,
            hover_name="Município",
        )
        
        # Reduzir tamanho das bolinhas
        fig.update_traces(marker=dict(size=8, sizemode="diameter", sizeref=2, opacity=0.7))
        
        fig.update_layout(
            hovermode="closest",
            height=600,
            width=800,
            showlegend=True,
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Mostrar correlação
        if len(filtered_df) > 1:
            corr = filtered_df[var_x].corr(filtered_df[var_y])
            st.markdown(f"**Correlação de Pearson**: {corr:.3f}")
    else:
        st.warning("Selecione duas variáveis diferentes")

# ============================================================================
# ABA 2: ANÁLISE COM FILTRO DE PERCENTIL
# ============================================================================
with tab2:
    st.header("Análise por Percentil")
    st.markdown("Selecione 2 variáveis para plotar (X vs Y) e filtre por percentil de uma 3ª variável")
    
    # Seletores
    col1, col2, col3 = st.columns(3)
    
    with col1:
        var_x_percentil = st.selectbox("Variável X (Horizontal)", options=numeric_cols, index=6, key="var_x_percentil")
    
    with col2:
        var_y_percentil = st.selectbox("Variável Y (Vertical)", options=numeric_cols, index=0, key="var_y_percentil")
    
    with col3:
        var_filter = st.selectbox("Variável para Filtrar", options=numeric_cols, index=1, key="var_filter")
    
    # Slider de percentil
    percentil_value = st.slider("Selecione o percentil", min_value=1, max_value=50, value=10, step=1)
    st.markdown(f"**Mostrando:** Top {percentil_value}% e Bottom {percentil_value}% de {var_filter}")
    
    if var_x_percentil and var_y_percentil and var_filter and var_x_percentil != var_y_percentil:
        # Calcular percentis
        p_low = filtered_df[var_filter].quantile(percentil_value / 100)
        p_high = filtered_df[var_filter].quantile(1 - percentil_value / 100)
        
        # Filtrar dados
        top_data = filtered_df[filtered_df[var_filter] >= p_high].copy()
        bottom_data = filtered_df[filtered_df[var_filter] <= p_low].copy()
        
        # Adicionar coluna de grupo
        top_data["Grupo"] = f"Top {percentil_value}%"
        bottom_data["Grupo"] = f"Bottom {percentil_value}%"
        
        plot_data = pd.concat([top_data, bottom_data], ignore_index=True)
        
        # Criar scatter
        fig_percentil = px.scatter(
            plot_data,
            x=var_x_percentil,
            y=var_y_percentil,
            color="Grupo",
            hover_data=["Município", "UF", TARGET_COLUMN, var_filter],
            title=f"{var_y_percentil} vs {var_x_percentil} (Filtrado por {var_filter})",
            color_discrete_map={
                f"Top {percentil_value}%": DIMENSION_COLORS["necessidades"],
                f"Bottom {percentil_value}%": DIMENSION_COLORS["bem_estar"],
            }
        )
        
        fig_percentil.update_traces(marker=dict(size=10, sizemode="diameter", opacity=0.7))
        fig_percentil.update_layout(
            height=600,
            width=800,
            hovermode="closest"
        )
        
        st.plotly_chart(fig_percentil, use_container_width=True)
        
        # Estatísticas
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"### Top {percentil_value}%")
            st.write(f"**Quantidade:** {len(top_data)} municípios")
            st.write(f"**Range de {var_filter}:** {top_data[var_filter].min():.2f} a {top_data[var_filter].max():.2f}")
        
        with col2:
            st.markdown(f"### Bottom {percentil_value}%")
            st.write(f"**Quantidade:** {len(bottom_data)} municípios")
            st.write(f"**Range de {var_filter}:** {bottom_data[var_filter].min():.2f} a {bottom_data[var_filter].max():.2f}")

# ============================================================================
# ABA 3: CORRELAÇÕES POR DIMENSÃO
# ============================================================================
with tab3:
    st.header("Correlações por Dimensão")
    st.markdown("Heatmaps de correlação para cada dimensão do IPS")
    
    # Mapeamento dos nomes em config.py para nomes corretos no CSV
    dimension_cols_mapping = {
        "Necessidades Humanas Básicas": {
            "core_cols": [
                "Nutrição e Cuidados Médicos Básicos",
                "Água e Saneamento",
                "Moradia",
                "Segurança Pessoal"
            ]
        },
        "Fundamentos do Bem-estar": {
            "core_cols": [
                "Acesso ao Conhecimento Básico",
                "Acesso à Informação e Comunicação",
                "Saúde e Bem-estar",
                "Qualidade do Meio Ambiente"
            ]
        },
        "Oportunidades": {
            "core_cols": [
                "Direitos Individuais",
                "Liberdades Individuais e de Escolha",
                "Inclusão Social",
                "Acesso à Educação Superior"
            ]
        }
    }
    
    # Criar 3 colunas para os heatmaps lado a lado
    cols = st.columns(3)
    
    for idx, (dim_name, dim_data) in enumerate(dimension_cols_mapping.items()):
        with cols[idx]:
            # Pegar colunas dessa dimensão
            dim_cols = [col for col in dim_data["core_cols"] if col in filtered_df.columns]
            
            if len(dim_cols) >= 2:
                # Calcular correlação
                corr_matrix = filtered_df[dim_cols].corr()
                
                # Criar heatmap com Plotly
                fig_dim = go.Figure(data=go.Heatmap(
                    z=corr_matrix.values,
                    x=corr_matrix.columns,
                    y=corr_matrix.columns,
                    colorscale="Viridis",
                    zmid=0,
                    text=np.round(corr_matrix.values, 2),
                    texttemplate="%{text}",
                    textfont={"size": 8},
                    colorbar=dict(title="Corr", len=0.5, thickness=15)
                ))
                
                fig_dim.update_layout(
                    title=dim_name,
                    height=400,
                    width=300,
                    xaxis=dict(tickangle=-45, tickfont=dict(size=8)),
                    yaxis=dict(tickfont=dict(size=8)),
                    margin=dict(l=50, r=50, t=50, b=100)
                )
                
                st.plotly_chart(fig_dim, use_container_width=True)
            else:
                st.info(f"Sem colunas suficientes para {dim_name}")

# ============================================================================
# ABA 4: CORRELAÇÕES CUSTOMIZADAS
# ============================================================================
with tab4:
    st.header("Correlações Customizadas")
    st.markdown("Selecione as variáveis para gerar um heatmap de correlação personalizado")
    
    selected_cols = st.multiselect(
        "Selecione as variáveis",
        options=numeric_cols,
        default=numeric_cols[:5],
        key="corr_cols"
    )
    
    if len(selected_cols) >= 2:
        corr_matrix = filtered_df[selected_cols].corr()
        
        # Criar heatmap com Plotly para melhor interatividade
        fig_heatmap = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.columns,
            colorscale="Viridis",
            zmid=0,
            text=np.round(corr_matrix.values, 2),
            texttemplate="%{text}",
            textfont={"size": 10},
            colorbar=dict(title="Correlação")
        ))
        
        fig_heatmap.update_layout(
            title="Matriz de Correlação",
            height=600,
            xaxis_title="Variáveis",
            yaxis_title="Variáveis"
        )
        
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Tabela de correlação
        st.markdown("### Tabela de Correlação")
        st.dataframe(corr_matrix.round(3), use_container_width=True)
    else:
        st.warning("Selecione pelo menos 2 variáveis")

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
