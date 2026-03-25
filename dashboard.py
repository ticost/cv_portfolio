# dashboard.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

def show():
    # ==============================
    # 📊 GERAR DADOS FICTÍCIOS
    # ==============================

    np.random.seed(42)

    datas = pd.date_range(start="2025-01-01", periods=90)

    clientes = ["Empresa A", "Empresa B", "Empresa C"]
    regioes = ["SP", "RJ", "MG"]

    df = pd.DataFrame({
        "data": np.random.choice(datas, 500),
        "cliente": np.random.choice(clientes, 500),
        "regiao": np.random.choice(regioes, 500),
        "chamados": np.random.randint(1, 10, 500),
        "sla": np.random.choice([0, 1], 500, p=[0.2, 0.8]),
        "tempo_resolucao": np.random.randint(1, 48, 500),
        "uptime": np.random.uniform(95, 100, 500),
        "produtividade": np.random.uniform(50, 100, 500)
    })

    # Financeiro
    df["receita"] = df["chamados"] * np.random.randint(200, 500)
    df["custo"] = df["chamados"] * np.random.randint(100, 300)

    # ==============================
    # 🎛️ FILTROS
    # ==============================

    st.sidebar.header("Filtros do Dashboard")

    cliente = st.sidebar.multiselect("Cliente", df["cliente"].unique(), default=df["cliente"].unique())
    regiao = st.sidebar.multiselect("Região", df["regiao"].unique(), default=df["regiao"].unique())

    data_range = st.sidebar.date_input(
        "Período",
        [df["data"].min(), df["data"].max()]
    )

    df = df[
        (df["cliente"].isin(cliente)) &
        (df["regiao"].isin(regiao)) &
        (df["data"] >= pd.to_datetime(data_range[0])) &
        (df["data"] <= pd.to_datetime(data_range[1]))
    ]

    # ==============================
    # 📊 KPIs PRINCIPAIS
    # ==============================

    total_chamados = df["chamados"].sum()
    sla_percent = df["sla"].mean() * 100
    tempo_medio = df["tempo_resolucao"].mean()
    uptime = df["uptime"].mean()
    produtividade = df["produtividade"].mean()

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Chamados", int(total_chamados))
    col2.metric("SLA (%)", f"{sla_percent:.2f}%")
    col3.metric("Tempo Médio (h)", f"{tempo_medio:.1f}")
    col4.metric("Uptime (%)", f"{uptime:.2f}")
    col5.metric("Produtividade (%)", f"{produtividade:.2f}")

    st.divider()

    # ==============================
    # 📈 TENDÊNCIA
    # ==============================

    df_trend = df.groupby("data")["chamados"].sum().reset_index()

    fig_trend = px.line(df_trend, x="data", y="chamados", title="Tendência de Chamados")
    st.plotly_chart(fig_trend, use_container_width=True)

    # ==============================
    # 🎯 META VS REALIZADO
    # ==============================

    meta = 300
    realizado = total_chamados

    df_meta = pd.DataFrame({
        "Tipo": ["Meta", "Realizado"],
        "Valor": [meta, realizado]
    })

    fig_meta = px.bar(df_meta, x="Tipo", y="Valor", title="Meta vs Realizado")
    st.plotly_chart(fig_meta, use_container_width=True)

    # ==============================
    # 📊 ANALÍTICO
    # ==============================

    col1, col2 = st.columns(2)

    fig_sla = px.histogram(df, x="sla", title="Distribuição SLA (0 = fora, 1 = dentro)")
    col1.plotly_chart(fig_sla, use_container_width=True)

    fig_regiao = px.pie(df, names="regiao", title="Chamados por Região")
    col2.plotly_chart(fig_regiao, use_container_width=True)

    # ==============================
    # ⚙️ OPERACIONAL
    # ==============================

    col1, col2 = st.columns(2)

    fig_prod = px.bar(
        df.groupby("cliente")["produtividade"].mean().reset_index(),
        x="cliente", y="produtividade",
        title="Produtividade por Cliente"
    )
    col1.plotly_chart(fig_prod, use_container_width=True)

    fig_uptime = px.box(df, y="uptime", title="Distribuição de Uptime")
    col2.plotly_chart(fig_uptime, use_container_width=True)

    # ==============================
    # 💰 FINANCEIRO
    # ==============================

    df_fin = df.groupby("data")[["receita", "custo"]].sum().reset_index()

    df_fin["lucro"] = df_fin["receita"] - df_fin["custo"]

    fig_fin = px.line(df_fin, x="data", y=["receita", "custo", "lucro"],
                      title="Financeiro (Receita vs Custo vs Lucro)")

    st.plotly_chart(fig_fin, use_container_width=True)

    # ==============================
    # 📦 PROJETOS (GANTT SIMPLES)
    # ==============================

    projetos = pd.DataFrame({
        "Projeto": ["Projeto A", "Projeto B", "Projeto C"],
        "Inicio": [datetime(2025,1,1), datetime(2025,2,1), datetime(2025,3,1)],
        "Fim": [datetime(2025,3,1), datetime(2025,4,1), datetime(2025,5,1)],
        "Progresso": [70, 50, 30],
        "Risco": ["Baixo", "Médio", "Alto"]
    })

    fig_gantt = px.timeline(projetos, x_start="Inicio", x_end="Fim", y="Projeto", color="Risco")
    st.plotly_chart(fig_gantt, use_container_width=True)

    # ==============================
    # 🎯 PORTFÓLIO (ROI)
    # ==============================

    projetos["Investimento"] = [10000, 15000, 20000]
    projetos["Retorno"] = [15000, 18000, 25000]

    projetos["ROI"] = ((projetos["Retorno"] - projetos["Investimento"]) / projetos["Investimento"]) * 100

    fig_roi = px.bar(projetos, x="Projeto", y="ROI", title="ROI por Projeto")
    st.plotly_chart(fig_roi, use_container_width=True)

    # ==============================
    # 📌 INSIGHT AUTOMÁTICO
    # ==============================

    st.subheader("📌 Insights")

    if sla_percent < 80:
        st.warning("⚠️ SLA abaixo do ideal. Necessário melhoria no atendimento.")
    else:
        st.success("✅ SLA dentro do esperado.")

    if df_fin["lucro"].mean() < 0:
        st.error("❌ Operação com prejuízo.")
    else:
        st.info("💰 Operação saudável com lucro.")