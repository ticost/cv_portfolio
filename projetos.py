import streamlit as st

def show():
    st.title("🚀 Projetos Realizados")

    projetos = [
        {
            "titulo": "CIA Matarazzo - Complexo Multiuso",
            "descricao": """
            Gerenciamento de um complexo composto por shoppings, dois hotéis (SORO e ROSEWOOD) 
            e coworking (AYA). Coordenação de equipes multidisciplinares para implantações de 
            plantas CAD, softwares, equipamentos e processos operacionais.
            """,
            "tecnologias": "Gestão de Projetos, Redes, CAD, Softwares Corporativos",
            "empresa": "9Net TI, Telecom e Serviços"
        },
        {
            "titulo": "Alubar - Projeto Internacional",
            "descricao": """
            Condução de projeto internacional em Memphis (EUA), além da gestão de firewalls 
            corporativos em localidades como Casa Rosada, Becancour, São Paulo, Coita, Miami, 
            Barcarena e Montenegro.
            """,
            "tecnologias": "Firewalls, Redes WAN, Gestão Internacional",
            "empresa": "9Net TI, Telecom e Serviços"
        },
        {
            "titulo": "BP Bunge - Refresh de Software",
            "descricao": """
            Liderança no refresh de software e equipamentos, garantindo modernização e 
            continuidade operacional com mínimo impacto nos negócios.
            """,
            "tecnologias": "Software Asset Management, Infraestrutura",
            "empresa": "9Net TI, Telecom e Serviços"
        },
        {
            "titulo": "Sistema de Gestão de Telefonia",
            "descricao": """
            Criação de sistema de gestão e relatórios para monitoramento e controle dos gastos 
            com telefonia na Sherwin-Williams, resultando na redução de um terço das despesas 
            com telefonia móvel.
            """,
            "tecnologias": "PHP, MySQL, HTML, CSS, Análise de Dados",
            "empresa": "Sherwin-Williams"
        },
        {
            "titulo": "Reestruturação de Comunicação - Anhanguera",
            "descricao": """
            Reestruturação e padronização da infraestrutura de comunicação em 54 unidades da 
            empresa, incluindo telefonia e cabeamento estruturado.
            """,
            "tecnologias": "Telefonia VOIP, Cabeamento Estruturado, Redes",
            "empresa": "Anhanguera Educacional"
        },
        {
            "titulo": "Chatbot Service Desk",
            "descricao": """
            Bot em Python integrado ao Telegram que abre chamados automaticamente e utiliza IA 
            para respostas inteligentes.
            """,
            "tecnologias": "Python, Telegram API, MariaDB, IA",
            "empresa": "Projeto Pessoal"
        }
    ]

    for i, projeto in enumerate(projetos):
        with st.container():
            st.subheader(f"📌 {projeto['titulo']}")
            st.caption(f"**Empresa:** {projeto['empresa']}")
            st.write(projeto['descricao'])
            st.markdown(f"**Tecnologias:** {projeto['tecnologias']}")
            
            if i < len(projetos) - 1:
                st.divider()

    st.divider()
    
    st.subheader("📊 Estatísticas de Projetos")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Projetos Entregues", "15+")
    col2.metric("Empresas Atendidas", "8")
    col3.metric("Países", "2")
    col4.metric("Anos de Experiência", "20+")