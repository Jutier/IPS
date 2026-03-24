"""
Configuração Centralizada - Dashboard IPS
"""

# ============================================================================
# COLORS - Paleta de Cores do Projeto
# ============================================================================
COLORS = {
    "dark_green": "#2f4236",      # Verde escuro - cor primária
    "dark_gray": "#333333",        # Cinza escuro - textos
    "sidebar_bg": "#A0B8E4",       # Azul claro - background sidebar
    "sidebar_text": "#333333",     # Cinza escuro - texto sidebar
    "beige": "#E8E5E0",           # Bege - background principal
}

# Cores das Dimensões do IPS
DIMENSION_COLORS = {
    "necessidades": "#62C3D9",     # Teal - Necessidades Humanas Básicas
    "bem_estar": "#F2A25C",        # Laranja - Fundamentos do Bem-estar
    "oportunidades": "#B5BF65",    # Olive - Oportunidades
}

# ============================================================================
# IPS STRUCTURE - Estrutura das 3 Dimensões e 12 Componentes
# ============================================================================
IPS_PILLARS = {
    "Necessidades Humanas Básicas": {
        "color": DIMENSION_COLORS["necessidades"],
        "components": [
            "Nutrição e Saúde Infantil",
            "Água e Saneamento",
            "Moradia",
            "Segurança Pessoal",
        ],
        "description": "Atende às necessidades mais fundamentais para sobrevivência e segurança.",
    },
    "Fundamentos do Bem-estar": {
        "color": DIMENSION_COLORS["bem_estar"],
        "components": [
            "Educação Básica",
            "Acesso a Informação e Comunicação",
            "Saúde e Bem-estar",
            "Sustentabilidade Ambiental",
        ],
        "description": "Fornece capacidades essenciais para participação social e desenvolvimento humano.",
    },
    "Oportunidades": {
        "color": DIMENSION_COLORS["oportunidades"],
        "components": [
            "Direitos Pessoais",
            "Liberdades Pessoais",
            "Inclusão Social",
            "Educação Superior",
        ],
        "description": "Oferece acesso para que indivíduos alcancem seu potencial completo.",
    },
}

# ============================================================================
# DATA COLUMNS
# ============================================================================
TARGET_COLUMN = "Índice de Progresso Social"
CONTEXT_COLUMNS = ["Área (km²)", "População 2022", "PIB per capita 2021"]

# ============================================================================
# PATHS
# ============================================================================
DATA_PATH = "data/ips24.csv"
DOCS_PATH = "docs_pdf_extracted.txt"

# ============================================================================
# STREAMLIT PAGE CONFIG
# ============================================================================
PAGE_CONFIG = {
    "page_title": "Dashboard IPS",
    "page_icon": "📊",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# ============================================================================
# METRICS INFO (para aba de estatísticas)
# ============================================================================
METRICS_FOR_STATS = [
    "Índice de Progresso Social",
    "População 2022",
    "PIB per capita 2021",
    "Área (km²)",
]
