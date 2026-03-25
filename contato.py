import streamlit as st
import os
from curriculo_resumo import get_resumo_curriculo

def show():
    st.title("📞 Contato")

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📱 Informações Pessoais")
        st.markdown("""
        **📍 Localização:** São Paulo, SP
        
        **📱 Celular:** (11) 98928-1468  
        
        **📧 Email:** silmar.tolotto@gmail.com  
        
        **🔗 LinkedIn:**  
        https://www.linkedin.com/in/silmar-tolotto-0a227716/
        
        **🐙 GitHub:**  
        https://github.com/ticost
        """)
    
    with col2:
        st.subheader("📄 Currículo")
        
        # Verificar se o arquivo PDF existe
        pdf_path = "Silmar 2025.pdf"
        
        if os.path.exists(pdf_path):
            with open(pdf_path, "rb") as file:
                st.download_button(
                    label="📥 Download Currículo (PDF)",
                    data=file,
                    file_name="Silmar_Tolotto_Curriculo_2025.pdf",
                    mime="application/pdf"
                )
        else:
            # Oferecer download do currículo em formato texto
            curriculo_texto = get_resumo_curriculo()
            st.download_button(
                label="📥 Download Currículo (TXT)",
                data=curriculo_texto,
                file_name="Silmar_Tolotto_Curriculo_2025.txt",
                mime="text/plain"
            )
            
            # Mostrar prévia
            with st.expander("📋 Visualizar Currículo"):
                st.markdown(curriculo_texto)
        
        st.subheader("🎯 Idiomas")
        st.markdown("""
        - Português: Nativo
        - Inglês: Básico
        """)

    st.divider()
    
    st.subheader("💬 Entre em contato")
    
    with st.form("contact_form"):
        nome = st.text_input("Nome *")
        email = st.text_input("Email *")
        assunto = st.text_input("Assunto")
        mensagem = st.text_area("Mensagem *")
        
        col1, col2, col3 = st.columns(3)
        with col2:
            submitted = st.form_submit_button("📨 Enviar Mensagem", use_container_width=True)
        
        if submitted:
            if nome and email and mensagem:
                st.success("✅ Mensagem enviada com sucesso! Entrarei em contato em breve.")
                st.balloons()
            else:
                st.error("❌ Por favor, preencha todos os campos obrigatórios (*)")