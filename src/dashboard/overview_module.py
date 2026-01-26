"""
Módulo de visão geral do dashboard
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.core.data_analyzer import DataAnalyzer

def render_overview(analyzer: 'DataAnalyzer'):
    """Renderizar painel de visão geral"""
    st.title("📈 Visão Geral dos Dados")
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total de Registros", f"{analyzer.data.shape[0]:,}")
    
    with col2:
        st.metric("Total de Colunas", analyzer.data.shape[1])
    
    with col3:
        missing = analyzer.data.isnull().sum().sum()
        st.metric("Valores Nulos", missing)
    
    with col4:
        duplicates = analyzer.data.duplicated().sum()
        st.metric("Duplicatas", duplicates)
    
    # Botão de limpeza
    if st.button("🔄 Limpar Dados Automáticamente"):
        with st.spinner("Limpando dados..."):
            stats = analyzer.clean_data()
            st.success(f"""
            Dados limpos com sucesso!
            - Duplicatas removidas: {stats['duplicates_removed']}
            - Valores nulos preenchidos: {stats['nulls_filled']}
            """)
            st.rerun()
    
    # Visualização dos dados
    st.subheader("📋 Visualização dos Dados")
    rows_to_show = st.slider("Linhas para mostrar", 5, 100, 10)
    st.dataframe(analyzer.data.head(rows_to_show), use_container_width=True)
    
    # Resumo estatístico
    st.subheader("📊 Resumo Estatístico")
    
    if analyzer.numeric_columns:
        summary_tab1, summary_tab2 = st.tabs(["Números", "Tipos de Dados"])
        
        with summary_tab1:
            st.dataframe(analyzer.data.describe(), use_container_width=True)
        
        with summary_tab2:
            dtype_df = pd.DataFrame(analyzer.data.dtypes, columns=['Tipo']).reset_index()
            dtype_df.columns = ['Coluna', 'Tipo']
            st.dataframe(dtype_df, use_container_width=True)
    
    # Distribuição de tipos
    st.subheader("🔧 Distribuição de Tipos de Dados")
    
    type_counts = {
        'Numéricas': len(analyzer.numeric_columns),
        'Categóricas': len(analyzer.categorical_columns),
        'Datas': len(analyzer.datetime_columns)
    }
    
    fig = px.pie(
        values=list(type_counts.values()),
        names=list(type_counts.keys()),
        title="Tipos de Colunas",
        hole=0.3
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Valores nulos por coluna
    st.subheader("⚠️ Valores Nulos por Coluna")
    
    null_counts = analyzer.data.isnull().sum()
    null_df = pd.DataFrame({
        'Coluna': null_counts.index,
        'Valores Nulos': null_counts.values,
        'Percentual': (null_counts.values / len(analyzer.data) * 100).round(2)
    })
    
    st.dataframe(
        null_df[null_df['Valores Nulos'] > 0],
        use_container_width=True,
        hide_index=True
    )