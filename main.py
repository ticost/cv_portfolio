import streamlit as st
import sobre
import projetos
import contato
import dashboard
import projetos_videos  # Importar a nova página de vídeos

st.set_page_config(
    page_title="Portfólio - Silmar Tolotto",
    page_icon="💻",
    layout="wide"
)

st.sidebar.title("Menu")
st.sidebar.image("https://via.placeholder.com/200x100.png?text=Silmar+Tolotto", use_container_width=True)

pagina = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Sobre", "Projetos", "Vídeos dos Projetos", "Contato"]  # Adicionar nova opção
)

if pagina == "Dashboard":
    dashboard.show()
elif pagina == "Sobre":
    sobre.show()
elif pagina == "Projetos":
    projetos.show()
elif pagina == "Vídeos dos Projetos":  # Nova página
    projetos_videos.show()
elif pagina == "Contato":
    contato.show()

st.sidebar.divider()
st.sidebar.caption("© 2025 - Silmar Tolotto")