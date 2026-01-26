"""
DataDash Analytics Platform - Ponto de entrada principal
"""
import streamlit as st
import sys
import os

# Adicionar src ao path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.core.data_analyzer import DataAnalyzer
from src.dashboard.overview_module import render_overview
from src.dashboard.exploratory_module import render_exploratory
from src.dashboard.timeseries_module import render_timeseries
from src.dashboard.clustering_module import render_clustering
from src.utils.config_loader import load_config
from src.utils.file_handler import handle_file_upload

# Carregar configurações
CONFIG = load_config()

def main():
    """Função principal da aplicação"""
    # Configuração da página
    st.set_page_config(
        page_title=CONFIG['app']['name'],
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # CSS customizado
    with open("static/css/custom_styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
    # Sidebar - Upload de dados
    st.sidebar.title("📁 Upload de Dados")
    uploaded_file = st.sidebar.file_uploader(
        "Carregue seu arquivo",
        type=CONFIG['data']['supported_formats']
    )
    
    # Inicializar analisador
    analyzer = DataAnalyzer()
    
    if uploaded_file:
        if analyzer.load_data(uploaded_file):
            st.sidebar.success("✅ Dados carregados com sucesso!")
            
            # Menu principal
            menu_options = [
                "📈 Visão Geral",
                "📊 Análise Exploratória",
                "📉 Séries Temporais",
                "🎯 Análise de Clusters",
                "⚙️ Configurações"
            ]
            
            selected_menu = st.sidebar.selectbox(
                "Selecione o módulo",
                menu_options
            )
            
            # Renderizar módulo selecionado
            if selected_menu == "📈 Visão Geral":
                render_overview(analyzer)
            elif selected_menu == "📊 Análise Exploratória":
                render_exploratory(analyzer)
            elif selected_menu == "📉 Séries Temporais":
                render_timeseries(analyzer)
            elif selected_menu == "🎯 Análise de Clusters":
                render_clustering(analyzer)
            else:
                render_settings()
        else:
            st.sidebar.error("❌ Erro ao carregar arquivo")
    else:
        # Tela inicial
        render_welcome_screen()

def render_welcome_screen():
    """Renderizar tela de boas-vindas"""
    st.markdown(f"<h1 class='main-header'>{CONFIG['app']['name']}</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.image("static/images/logo.png", width=200)
        
        st.markdown("""
        <div style='text-align: center; padding: 2rem;'>
            <h2>Bem-vindo à Plataforma de Análise de Dados</h2>
            <p>Carregue seu arquivo para começar a análise.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Dataset de exemplo
        if st.button("🎯 Carregar Dataset de Exemplo (Iris)"):
            example_path = "data/raw/sample_datasets/iris_dataset.csv"
            if os.path.exists(example_path):
                st.session_state.example_loaded = True
                st.rerun()
            else:
                st.error("Dataset de exemplo não encontrado")

def render_settings():
    """Renderizar configurações"""
    st.title("⚙️ Configurações")
    
    with st.expander("Configurações da Aplicação"):
        st.write(f"**Versão:** {CONFIG['app']['version']}")
        st.write(f"**Modo Debug:** {CONFIG['app']['debug']}")
        
    with st.expander("Configurações de Dados"):
        st.write(f"**Tamanho máximo de upload:** {CONFIG['data']['max_upload_size_mb']} MB")
        st.write(f"**Formatos suportados:** {', '.join(CONFIG['data']['supported_formats'])}")

if __name__ == "__main__":
    main()