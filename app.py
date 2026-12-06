import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Midias Sociais - Projeto V-B", layout="wide")
st.title("Projeto Integrador V-B - Midias Sociais")
st.write("Colegio Esperanca | Coleta publica no Bluesky | Analise com Hadoop / Hive")
df = pd.read_csv("data/sample/Dados-Bluesky.csv")
df = df.dropna(subset=["palavra_busca"])
col1, col2 = st.columns(2)
col1.metric("Total de posts", len(df))
col2.metric("Palavras buscadas", df["palavra_busca"].nunique())
st.subheader("Posts por palavra buscada")
graf = df.groupby("palavra_busca").size().reset_index(name="total")
fig = px.bar(graf, x="palavra_busca", y="total")
st.plotly_chart(fig, use_container_width=True)
st.subheader("Todos os posts coletados")
st.dataframe(df, use_container_width=True)
