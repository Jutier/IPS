# 📊 IPS Dashboard

Dashboard interativo para exploração do **Índice de Progresso Social** dos 5.570 municípios brasileiros.

## 🚀 Como Usar

### Local
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### Online
[Deploy no Streamlit Cloud](https://seu-projeto.streamlit.app)

## 📁 Estrutura

- `app.py` - Entrada principal
- `pages/` - 3 páginas (Visão Geral, Análise, Random Forest)
- `data/ips24.csv` - Dataset
- `config.py` - Configurações centralizadas

## 📊 Funcionalidades

- Filtro por estado
- Visualizações interativas com Plotly
- Análise de correlações
- Rankings e estatísticas

## 👤 Autor

Ricardo Gava Rodrigues Junior - UFRGS

**Versão:** v0.1
