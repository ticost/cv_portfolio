# projetos_videos.py
import streamlit as st
import os
from pathlib import Path

def show():
    st.title("🎥 Projetos Concluídos")
    st.markdown("### Galeria de Vídeos dos Projetos Desenvolvidos")
    st.markdown("---")
    
    # Estrutura dos projetos com seus respectivos vídeos
    projetos = {
        "ADM Rede": {
            "video": "imagens/ADM Rede.mp4",
            "descricao": """
            **Administração de Redes Corporativas**
            - Configuração e gerenciamento de switches e roteadores
            - Monitoramento de tráfego de rede
            - Implementação de políticas de QoS
            - Gestão de VLANs e sub-redes
            """
        },
        "Checklist PHP": {
            "video": "imagens/checklist-em php.mp4",
            "descricao": """
            **Sistema de Checklist em PHP**
            - Sistema web para gestão de tarefas e verificações
            - Controle de pendências e prazos
            - Relatórios automatizados
            - Interface responsiva e intuitiva
            """
        },
        "ERP": {
            "video": "imagens/erp.mp4",
            "descricao": """
            **Sistema ERP Personalizado**
            - Gestão integrada de processos empresariais
            - Módulos de estoque, vendas e financeiro
            - Controle de fornecedores e clientes
            - Relatórios gerenciais em tempo real
            """
        },
        "Passagem": {
            "video": "imagens/passagem.mp4",
            "descricao": """
            **Sistema de Controle de Passagem**
            - Gestão de chamados e demandas
            - Controle de SLA e prioridades
            - Histórico de atendimentos
            - Dashboard com indicadores de performance
            """
        },
        "PDCA e Projetos": {
            "video": "imagens/pdca e projetos.mp4",
            "descricao": """
            **Ferramenta de Gestão PDCA**
            - Metodologia de melhoria contínua
            - Planejamento e acompanhamento de projetos
            - Gestão de indicadores e metas
            - Ciclo Plan-Do-Check-Act integrado
            """
        },
        "Rack": {
            "video": "imagens/rack.mp4",
            "descricao": """
            **Infraestrutura de Datacenter - Rack**
            - Organização e padronização de equipamentos
            - Gerenciamento de cabos e conectividade
            - Monitoramento de temperatura e energia
            - Documentação completa da infraestrutura
            """
        },
        "Horas": {
            "video": "imagens/Horas.mp4",
            "descricao": """
            **Sistema de Controle de Horas**
            - Registro de horas trabalhadas e atividades
            - Relatórios de produtividade e eficiência  
            """
        }
    }
    
    # Exibir projetos em grid (2 colunas)
    col1, col2 = st.columns(2)
    
    projetos_lista = list(projetos.items())
    
    for i, (nome, info) in enumerate(projetos_lista):
        # Alternar entre col1 e col2
        col = col1 if i % 2 == 0 else col2
        
        with col:
            with st.container(border=True):
                st.subheader(f"📁 {nome}")
                
                # Verificar se o vídeo existe
                video_path = info["video"]
                if os.path.exists(video_path):
                    # Exibir vídeo
                    with open(video_path, "rb") as video_file:
                        video_bytes = video_file.read()
                        st.video(video_bytes)
                else:
                    # Placeholder caso vídeo não exista
                    st.warning(f"🎬 Vídeo do projeto '{nome}' não encontrado. Verifique o arquivo: {video_path}")
                    # Placeholder visual
                    st.markdown("""
                    <div style="background-color: #f0f2f6; padding: 50px; text-align: center; border-radius: 10px;">
                        🎥 <strong>Prévia do Vídeo</strong><br>
                        <small>Arquivo de vídeo não disponível</small>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Descrição do projeto
                with st.expander("📋 Detalhes do Projeto"):
                    st.markdown(info["descricao"])
                    st.markdown("---")
                    st.caption("🎯 Tecnologias utilizadas: Python, PHP, MySQL, HTML/CSS, JavaScript, Power BI")
    
    st.markdown("---")
    
    # Seção adicional de tecnologias utilizadas
    st.subheader("🛠️ Tecnologias e Ferramentas")
    
    tech_col1, tech_col2, tech_col3, tech_col4 = st.columns(4)
    
    with tech_col1:
        st.markdown("**Backend**")
        st.markdown("- Python\n- PHP\n- SQL Server\n- MySQL")
    
    with tech_col2:
        st.markdown("**Frontend**")
        st.markdown("- HTML5/CSS3\n- JavaScript\n- Streamlit\n- Bootstrap")
    
    with tech_col3:
        st.markdown("**Infraestrutura**")
        st.markdown("- Windows Server\n- Linux\n- VMware\n- Hyper-V")
    
    with tech_col4:
        st.markdown("**Ferramentas**")
        st.markdown("- Power BI\n- Zabbix\n- Grafana\n- Git/GitHub")
    
    st.markdown("---")
    
    # Botão para voltar ao topo
    if st.button("⬆️ Voltar ao topo", use_container_width=True):
        st.markdown('<meta http-equiv="refresh" content="0">', unsafe_allow_html=True)