"""
Página Dashboard - Visão Geral (Overview) do IPS Brasil 2024
5 abas: O Que é IPS, Estrutura, Metodologia, Estatísticas, Rankings
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
from config import COLORS, DIMENSION_COLORS, IPS_PILLARS, TARGET_COLUMN, CONTEXT_COLUMNS
from data.loader import get_data

# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(page_title="Dashboard - IPS Brasil", layout="wide", initial_sidebar_state="expanded")

# ============================================================================
# LOAD DATA (tem que ser antes da sidebar para usar no filtro)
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
    selected_state = st.selectbox("Filtrar por Estado", options=available_states, key="state_filter")

# ============================================================================
# APPLY STATE FILTER
# ============================================================================
selected_state = st.session_state.get("state_filter", "Todos")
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

st.title("📊 Dashboard - Visão Geral do IPS")
st.markdown("Índice de Progresso Social Brasil 2024")

# ============================================================================
# TABS
# ============================================================================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📚 O Que é IPS?",
    "🏗️ Estrutura do IPS",
    "⚙️ Metodologia",
    "📊 Estatísticas dos Dados",
    "🏆 Rankings",
    "📋 Dados Completos"
])

# ============================================================================
# ABA 1: O QUE É IPS?
# ============================================================================
with tab1:
    st.header("O Que é Índice de Progresso Social?")
    
    st.markdown("""
    ### Definição
    
    O **Índice de Progresso Social (IPS)** é uma ferramenta que mede o desempenho social 
    e ambiental de territórios em todas as geografias (países, estados, municípios e até 
    comunidades).
    
    **Progresso Social** é definido como:
    > *"A capacidade da sociedade em satisfazer as necessidades humanas básicas, 
    > estabelecer as estruturas que garantem qualidade de vida aos cidadãos e dar 
    > oportunidades para que todos os indivíduos possam atingir seu potencial máximo."*
    
    ---
    
    ### 4 Princípios Fundamentais do IPS
    """)
    
    # Cards com os 4 princípios
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div style='background-color: {DIMENSION_COLORS["necessidades"]}; padding: 20px; border-radius: 8px; color: white; margin-bottom: 20px;'>
        <h4>1️⃣ Indicadores Sociais e Ambientais</h4>
        <p>Mede o progresso socioambiental diretamente, sem indicadores econômicos.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style='background-color: {DIMENSION_COLORS["oportunidades"]}; padding: 20px; border-radius: 8px; color: white; margin-bottom: 20px;'>
        <h4>3️⃣ Orientador para Políticas Públicas</h4>
        <p>Ferramenta prática para planejamento e avaliação de políticas e investimentos sociais.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style='background-color: {COLORS["dark_green"]}; padding: 20px; border-radius: 8px; color: white; margin-bottom: 20px;'>
        <h4>2️⃣ Foco nos Resultados</h4>
        <p>Mede outcomes (resultados), não inputs (investimentos realizados).</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style='background-color: {DIMENSION_COLORS["bem_estar"]}; padding: 20px; border-radius: 8px; color: white; margin-bottom: 20px;'>
        <h4>4️⃣ Relevância Holística</h4>
        <p>Mede progresso de forma abrangente, englobando todas as geografias.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("""
    ### Histórico
    
    - **2014**: Lançamento do primeiro IPS Global para 170 países (Prof. Michael Porter - Harvard Business School)
    - **2014**: Primeira aplicação subnacional - IPS Amazônia (Brasil - Imazon)
    - **2024**: **IPS Brasil** - Primeira vez que o índice abrange todos os 5.570 municípios de um país
    
    #### O Brasil no Contexto Global
    
    - O Brasil caiu do **46º lugar em 2014** para o **67º lugar em 2024** no ranking global de progresso social
    - Apesar da economia continuar crescendo, os níveis de desigualdade social e econômica se agravaram
    - O desempenho municipal varia significativamente entre regiões
    
    #### Por Que o IPS?
    
    > "Embora rendas mais altas estejam associadas a um maior progresso social, 
    > o PIB sozinho não necessariamente determina o nível de progresso social de uma região."
    
    O IPS complementa medidas de desenvolvimento, pois apenas crescimento econômico sem 
    progresso social pode resultar em **degradação ambiental**, **aumento da desigualdade** 
    e **conflitos sociais**.
    """)

# ============================================================================
# ABA 2: ESTRUTURA DO IPS
# ============================================================================
with tab2:
    st.header("Estrutura do IPS Brasil 2024")
    
    st.markdown("""
    O IPS é organizado em **3 Dimensões**, **12 Componentes** e **53 Indicadores**.
    
    Cada dimensão representa uma etapa da progressão de bem-estar:
    """)
    
    # 3 Colunas para as dimensões
    col1, col2, col3 = st.columns(3)
    
    dimensions = list(IPS_PILLARS.items())
    
    # Dimensão 1
    with col1:
        dim_name, dim_data = dimensions[0]
        st.markdown(f"""
        <div style='background-color: {dim_data["color"]}; padding: 20px; border-radius: 8px; color: white;'>
        <h3 style='margin-top: 0;'>{dim_name.split("(")[0].strip()}</h3>
        <p style='font-size: 0.9rem;'>{dim_data["description"]}</p>
        <hr style='border-color: rgba(255,255,255,0.3);'>
        <p style='font-weight: bold; margin-bottom: 10px;'>4 Componentes:</p>
        <ul style='margin: 0; padding-left: 20px;'>
        {''.join([f'<li style="font-size: 0.85rem;">{comp}</li>' for comp in dim_data["components"]])}
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Dimensão 2
    with col2:
        dim_name, dim_data = dimensions[1]
        st.markdown(f"""
        <div style='background-color: {dim_data["color"]}; padding: 20px; border-radius: 8px; color: white;'>
        <h3 style='margin-top: 0;'>{dim_name.split("(")[0].strip()}</h3>
        <p style='font-size: 0.9rem;'>{dim_data["description"]}</p>
        <hr style='border-color: rgba(255,255,255,0.3);'>
        <p style='font-weight: bold; margin-bottom: 10px;'>4 Componentes:</p>
        <ul style='margin: 0; padding-left: 20px;'>
        {''.join([f'<li style="font-size: 0.85rem;">{comp}</li>' for comp in dim_data["components"]])}
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Dimensão 3
    with col3:
        dim_name, dim_data = dimensions[2]
        st.markdown(f"""
        <div style='background-color: {dim_data["color"]}; padding: 20px; border-radius: 8px; color: white;'>
        <h3 style='margin-top: 0;'>{dim_name.split("(")[0].strip()}</h3>
        <p style='font-size: 0.9rem;'>{dim_data["description"]}</p>
        <hr style='border-color: rgba(255,255,255,0.3);'>
        <p style='font-weight: bold; margin-bottom: 10px;'>4 Componentes:</p>
        <ul style='margin: 0; padding-left: 20px;'>
        {''.join([f'<li style="font-size: 0.85rem;">{comp}</li>' for comp in dim_data["components"]])}
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### Mapeamento de Componentes")
    
    # Tabela com os 12 componentes
    components_data = []
    for dim_name, dim_data in IPS_PILLARS.items():
        for idx, comp in enumerate(dim_data["components"]):
            components_data.append({
                "Dimensão": dim_name.split("(")[0].strip(),
                "Componente": comp,
                "Índice": idx + 1,
            })
    
    components_df = pd.DataFrame(components_data)
    st.dataframe(components_df, use_container_width=True, hide_index=True)

# ============================================================================
# ABA 3: METODOLOGIA
# ============================================================================
with tab3:
    st.header("Metodologia do Cálculo")
    
    st.markdown("""
    ### Escala do Índice
    
    O IPS varia de **0 (pior)** a **100 (melhor)**.
    
    ---
    
    ### Fórmula de Cálculo
    
    A estrutura do cálculo segue uma hierarquia:
    """)
    
    # Renderizar fórmulas com LaTeX
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### Nível 1: Componentes")
        st.latex(r"Componente = \frac{x - \text{Mínimo}}{{\text{Máximo} - \text{Mínimo}}}")
        st.caption("Onde x = valor bruto do componente para o município")
    
    with col2:
        st.markdown("#### Nível 2: Dimensões")
        st.latex(r"Dimensão = \frac{\sum Componentes}{n}")
        st.caption("Média simples dos componentes")
    
    with col3:
        st.markdown("#### Nível 3: IPS Total")
        st.latex(r"IPS = \frac{\text{Dim1} + \text{Dim2} + \text{Dim3}}{3}")
        st.caption("Média simples das 3 dimensões")
    
    st.markdown("---")
    st.markdown("""
    ### Indicadores
    
    - **Total de Indicadores**: 53 indicadores diretos do IPS
    - **Fonte**: Instituto Brasileiro de Geografia e Estatística (IBGE), Ministério da Saúde, 
      Ministério da Cidadania, e outras agências oficiais
    - **Critérios de Seleção**:
      1. Ser social ou ambiental
      2. Medir resultado (outcome), não investimento (input)
      3. Ter fonte confiável e pública
      4. Ser dado recente (máximo 5 anos)
      5. Ter disponibilidade para >95% dos territórios
    
    ### Análise de Componentes Principais (ACP)
    
    - Cada componente é calculado usando **pesos** obtidos através de ACP
    - Valida a confiabilidade dos indicadores (testes Kaiser Meyer-Olkin e Alfa de Cronbach)
    - Garante comparabilidade estatística entre regiões
    
    ### Atualização Anual
    
    - A partir de 2024, o IPS Brasil será **atualizado anualmente**
    - Permite comparar desempenho socioambiental dos municípios ao longo do tempo
    - Contribui para aperfeiçoamento de políticas públicas
    """)

# ============================================================================
# ABA 4: ESTATÍSTICAS DOS DADOS
# ============================================================================
with tab4:
    st.header("Estatísticas dos Dados")
    
    st.markdown("### Visão Geral do Dataset")
    
    # Subseção 4a: Overview em cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total de Municípios", f"{len(filtered_df):,}")
    with col2:
        st.metric("Unidades Federativas", str(filtered_df["UF"].nunique()))
    with col3:
        st.metric("Total de Colunas", str(filtered_df.shape[1]))
    with col4:
        st.metric("Indicadores IPS", "53")
    
    st.markdown("---")
    st.markdown("### Principais Métricas")
    
    # Subseção 4b: Principais métricas com IPS + 3 dimensões (com cores!)
    metrics_cols = st.columns(4)
    
    # IPS - Índice de Progresso Social
    if TARGET_COLUMN in filtered_df.columns:
        with metrics_cols[0]:
            st.metric(
                "Índice de Progresso Social",
                f"{filtered_df[TARGET_COLUMN].mean():,.1f}",
                f"Min: {filtered_df[TARGET_COLUMN].min():,.1f} | Max: {filtered_df[TARGET_COLUMN].max():,.1f}"
            )
    
    # 3 Dimensões com suas cores - Nome exato das colunas
    dimension_mapping = {
        "necessidades": "Necessidades Humanas Básicas",
        "bem_estar": "Fundamentos do Bem-estar",
        "oportunidades": "Oportunidades"
    }
    
    for idx, (dim_key, dim_col_name) in enumerate(dimension_mapping.items()):
        if dim_col_name in filtered_df.columns:
            with metrics_cols[idx + 1]:
                st.markdown(f"""
                <div style='padding: 15px; border-left: 4px solid {DIMENSION_COLORS[dim_key]}; background-color: #f9f9f9; border-radius: 4px;'>
                    <p style='margin: 0; font-weight: bold; font-size: 0.85rem; color: #333;'>{dim_col_name}</p>
                    <p style='margin: 8px 0 0 0; font-size: 1.5rem; font-weight: bold; color: {DIMENSION_COLORS[dim_key]};'>{filtered_df[dim_col_name].mean():,.1f}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.75rem; color: #666;'>Mín: {filtered_df[dim_col_name].min():,.1f} | Máx: {filtered_df[dim_col_name].max():,.1f}</p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### Estatísticas Completas (Todas as Colunas)")
    
    # Subseção 4c: Tabela completa com stats de TODAS as colunas numéricas
    numeric_cols = filtered_df.select_dtypes(include=[np.number]).columns.tolist()
    
    if numeric_cols:
        stats_data = []
        for col in numeric_cols:
            stats_data.append({
                "Coluna": col,
                "Mínimo": f"{filtered_df[col].min():,.2f}",
                "Máximo": f"{filtered_df[col].max():,.2f}",
                "Média": f"{filtered_df[col].mean():,.2f}",
                "Mediana": f"{filtered_df[col].median():,.2f}",
            })
        
        stats_complete_df = pd.DataFrame(stats_data)
        st.dataframe(stats_complete_df, use_container_width=True, hide_index=True, height=400)
    
    st.markdown("---")
    st.markdown("### Distribuição do Índice de Progresso Social")
    
    # Subseção 4d: Histograma
    if TARGET_COLUMN in filtered_df.columns and len(filtered_df) > 0:
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=filtered_df[TARGET_COLUMN],
            nbinsx=30,
            marker_color=DIMENSION_COLORS["necessidades"],
            name="Frequência"
        ))
        fig.update_layout(
            title="Distribuição dos Municípios por IPS",
            xaxis_title="Índice de Progresso Social",
            yaxis_title="Número de Municípios",
            hovermode="x unified",
            showlegend=False,
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# ABA 5: RANKINGS & DOWNLOAD
# ============================================================================
with tab5:
    st.header("Rankings e Dados Completos")
    
    # Subseção 5a: Top e Bottom
    st.markdown("### Top 10 Melhores vs Top 10 Piores")
    
    if TARGET_COLUMN in filtered_df.columns and len(filtered_df) > 0:
        top_10 = filtered_df.nlargest(10, TARGET_COLUMN)[["Município", "UF", TARGET_COLUMN]]
        bottom_10 = filtered_df.nsmallest(10, TARGET_COLUMN)[["Município", "UF", TARGET_COLUMN]]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🏆 Top 10 Melhores")
            st.dataframe(
                top_10.reset_index(drop=True),
                use_container_width=True,
                hide_index=True,
            )
        
        with col2:
            st.markdown("#### 📉 Top 10 Piores")
            st.dataframe(
                bottom_10.reset_index(drop=True),
                use_container_width=True,
                hide_index=True,
            )

# ============================================================================
# ABA 6: DADOS COMPLETOS
# ============================================================================
with tab6:
    st.header("Dados Completos")
    
    st.markdown(f"""
    Tabela interativa com **{len(filtered_df):,} municípios** e seus indicadores.
    Use a busca integrada para filtrar por município ou estado.
    """)
    
    st.markdown("### Tabela Completa de Dados")
    
    # Tabela completa com filtro
    st.dataframe(filtered_df, use_container_width=True, height=400)
    
    st.markdown("---")
    
    # Botão de download
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="📥 Baixar Dados (CSV)",
        data=csv,
        file_name="ips24_municípios.csv",
        mime="text/csv",
        use_container_width=True,
    )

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
