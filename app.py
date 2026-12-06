# app.py - Painel Colégio Esperança
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Painel Colégio Esperança", layout="wide")
st.title("Painel - Mídias Sociais | Colégio Esperança")
st.write("Dados públicos do Bluesky - sem foto de criança, sem dado de aluno.")

df = pd.read_csv("data/sample/Dados-Bluesky.csv")
df = df.rename(columns={"palavra_busca": "palavra_chave", "nome_autor": "autor", "data": "data_post"})
for col in ["palavra_chave", "texto", "autor", "data_post", "curtidas", "reposts", "respostas", "link"]:
    if col not in df.columns:
        df[col] = ""
df = df.dropna(subset=["texto"])
df = df[df["texto"].astype(str).str.strip() != ""]
df["data_post"] = df["data_post"].astype(str).str[:10]
st.sidebar.header("Filtros")
palavras = ["Todas"] + sorted(df["palavra_chave"].astype(str).unique().tolist())
escolha = st.sidebar.selectbox("Palavra-chave", palavras)
if escolha != "Todas":
    df_filtrado = df[df["palavra_chave"].astype(str) == escolha]
else:
    df_filtrado = df

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de posts", len(df_filtrado))
col2.metric("Total de curtidas", int(pd.to_numeric(df_filtrado["curtidas"], errors="coerce").fillna(0).sum()))
col3.metric("Total de reposts", int(pd.to_numeric(df_filtrado["reposts"], errors="coerce").fillna(0).sum()))
col4.metric("Total de respostas", int(pd.to_numeric(df_filtrado["respostas"], errors="coerce").fillna(0).sum()))

st.subheader("Posts por palavra-chave")
st.bar_chart(df_filtrado["palavra_chave"].value_counts())
st.subheader("Top 10 autores")
st.bar_chart(df_filtrado["autor"].value_counts().head(10))
st.subheader("Tabela de posts")
st.dataframe(df_filtrado[["data_post", "palavra_chave", "autor", "texto", "curtidas", "reposts", "respostas", "link"]], width="stretch")
col2.metric("Total de curtidas", int(pd.to_numeric(df_filtrado["curtidas"], errors="coerce").fillna(0).sum()))
col3.metric("Total de reposts", int(pd.to_numeric(df_filtrado["reposts"], errors="coerce").fillna(0).sum()))
col4.metric("Total de respostas", int(pd.to_numeric(df_filtrado["respostas"], errors="coerce").fillna(0).sum()))

st.subheader("Posts por palavra-chave")
st.bar_chart(df_filtrado["palavra_chave"].value_counts())
st.subheader("Top 10 autores")
st.bar_chart(df_filtrado["autor"].value_counts().head(10))
st.subheader("Tabela de posts")
st.dataframe(df_filtrado[["data_post", "palavra_chave", "autor", "texto", "curtidas", "reposts", "respostas", "link"]], width="stretch")