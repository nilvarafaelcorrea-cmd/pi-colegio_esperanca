# Projeto Integrador V-B - Midias Sociais - Colegio Esperanca
# Aluna: Nilva Pereira Barbosa
# Arquivo: busca_bluesky.py
# O que faz: busca posts PUBLICOS na Bluesky com as 10 palavras do projeto
# e salva tudo em dados/dados_bluesky.csv
# Uso: python busca_bluesky.py
# Requisitos: pip install requests

import requests
import csv
import time
import os

# 10 palavras do projeto - NAO mudar, sao as do trabalho
PALAVRAS = [
    "educacao",
    "escola",
    "midias sociais",
    "redes sociais",
    "sala de aula",
    "professor",
    "aluno",
    "aprendizagem",
    "colegio",
    "Goiania",
]

# Pasta onde o CSV vai ser salvo
PASTA_DADOS = os.path.join(os.path.dirname(__file__), "..", "dados")
ARQUIVO_CSV = os.path.join(PASTA_DADOS, "dados_bluesky.csv")

def buscar_palavra(palavra, limite=25):
    """Busca posts publicos na Bluesky para uma palavra."""
    url = "https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts"
    params = {"q": palavra, "limit": limite}
    try:
        resposta = requests.get(url, params=params, timeout=30)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados.get("posts", [])
    except Exception as e:
        print(f"Erro ao buscar '{palavra}': {e}")
        return []

def main():
    os.makedirs(PASTA_DADOS, exist_ok=True)
    print("Projeto Integrador V-B - Colegio Esperanca")
    print("Buscando posts publicos na Bluesky...")
    print("-" * 50)

    linhas = []
    for palavra in PALAVRAS:
        print(f"Buscando: {palavra} ...")
        posts = buscar_palavra(palavra)
        print(f"  Encontrados: {len(posts)} posts")
        for p in posts:
            autor = p.get("author", {})
            record = p.get("record", {})
            linhas.append({
                "palavra_busca": palavra,
                "autor": autor.get("handle", ""),
                "nome_autor": autor.get("displayName", ""),
                "data": record.get("createdAt", ""),
                "texto": record.get("text", "").replace("\n", " ").replace("\r", " "),
                "curtidas": p.get("likeCount", 0),
                "reposts": p.get("repostCount", 0),
                "respostas": p.get("replyCount", 0),
                "link": f"https://bsky.app/profile/{autor.get('handle','')}/post/{p.get('uri','').split('/')[-1]}",
            })
        time.sleep(1)  # pausa para nao sobrecarregar a API

    # Salva CSV
    colunas = ["palavra_busca", "autor", "nome_autor", "data", "texto", "curtidas", "reposts", "respostas", "link"]
    with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(linhas)

    print("-" * 50)
    print(f"Pronto! Total: {len(linhas)} posts salvos em:")
    print(f"{ARQUIVO_CSV}")
    print("Agora voce pode abrir o CSV no Excel ou usar no Streamlit / Hive.")

if __name__ == "__main__":
    main()
