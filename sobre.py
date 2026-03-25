import streamlit as st

def show():
    st.title("Silmar Tolotto")

    st.subheader("Infraestrutura | Automação | Python | Gestão de Projetos")

    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.write("""
        Profissional com mais de 20 anos de experiência em coordenação de infraestrutura de TI 
        e gestão de projetos, liderando equipes técnicas e implementando soluções tecnológicas 
        para otimizar ambientes corporativos complexos.
        
        Atuo com foco em alta disponibilidade, segurança da informação, automação e eficiência 
        operacional. Possuo ampla vivência em planejamento estratégico de infraestrutura, 
        administração de servidores, redes, virtualização e governança de processos.
        
        Conduzi projetos de modernização de data centers, atualização de equipamentos e 
        redesenho de processos em empresas nacionais e internacionais. Reconhecido pela 
        liderança colaborativa, gestão de riscos e custos, inovação contínua e experiência 
        docente voltada ao desenvolvimento de equipes e disseminação de conhecimento técnico.
        """)

    with col2:
        st.image("https://via.placeholder.com/300x300.png?text=Silmar+Tolotto", 
                 caption="Silmar Tolotto")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("💼 Experiência")
        st.markdown("""
        **Analista de Infraestrutura de TI**  
        Conversys IT Solutions | jan/2025 - atual
        
        **Professor**  
        Fundo Social de São Paulo | nov/2023 - abr/2025
        
        **Gerente de Projetos**  
        9Net TI, Telecom e Serviços | jun/2022 - set/2023
        
        **Coordenador de TI**  
        TFA Tecnologia | out/2020 - jun/2022
        
        **Coordenador de TI**  
        Sherwin-Williams | mar/2013 - jun/2019
        """)

    with col2:
        st.subheader("🎓 Formação")
        st.markdown("""
        **Administração de Redes de Computadores e Internet**  
        Universidade Nove de Julho - 2002
        
        **Certificações Recentes:**
        - Fluência - Fundamentos da IA (Senac SP - 2025)
        - Microsoft Power BI para Data Science (2025)
        - Fundamentos de Data Science e IA (2025)
        - AI-900 - Fundamentos de IA no Azure (2025)
        - Python - Advanced Module (FATEC-SP - 2025)
        - Soluções de IA no GitHub (2025)
        """)

    with col3:
        st.subheader("🛠️ Tecnologias")
        st.markdown("""
        **Infraestrutura**
        - Windows Server (2008/2012 R2)
        - Linux
        - VMware / Hyper-V
        - Redes WAN/LAN/WLAN
        
        **Monitoramento**
        - Zabbix
        - Grafana
        - APIs
        
        **Desenvolvimento**
        - Python
        - MySQL / SQL Server
        - PHP / HTML / CSS
        - Power BI
        - APIs REST
        
        **Ferramentas**
        - Microsoft 365
        - Exchange Online
        - ITIL
        - Gestão de Projetos
        """)