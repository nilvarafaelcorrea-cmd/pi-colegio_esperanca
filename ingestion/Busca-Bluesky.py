# Projeto Integrador V-B - Midias Sociais - Colegio Esperanca
# Aluna: Nilva Pereira Barbosa
# Arquivo: Busca-Bluesky.py - VERSAO CORRIGIDA (com User-Agent)
# O que faz: busca posts PUBLICOS na Bluesky com as 10 palavras do projeto
# Uso: python Busca-Bluesky.py
# Requisitos: python -m pip install requests

import requests
import csv
import time
import os

# 10 palavras do projeto - NAO mudar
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

# Salva na mesma pasta do codigo, com o mesmo nome que ja esta no GitHub
ARQUIVO_CSV = os.path.join(os.path.dirname(__file__), "Dados-Bluesky.csv")

# A Bluesky bloqueia (403) quando nao tem User-Agent. Agora tem.
HEADERS = {
    "User-Agent": "Projeto-Integrador-VB-Colegio-Esperanca/1.0 (estudo academico, contato: projeto escolar)",
    "Accept": "application/json",
}

def buscar_palavra(palavra, limite=25):
    # Tenta primeiro o endpoint publico, depois o principal
    urls = [
        "https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts",
        "https://bsky.social/xrpc/app.bsky.feed.searchPosts",
    ]
    for url in urls:
        try:
            resposta = requests.get(url, params={"q": palavra, "limit": limite}, headers=HEADERS, timeout=30)
            if resposta.status_code == 200:
                return resposta.json().get("posts", [])
            print(f"  Aviso {palavra}: {url} devolveu {resposta.status_code}, tentando proximo...")
        except Exception as e:
            print(f"  Aviso {palavra}: erro em {url}: {e}")
    return []

def main():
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
            texto = record.get("text", "").replace("\n", " ").replace("\r", " ").replace(",", " ")
            linhas.append({
                "palavra_busca": palavra,
                "autor": autor.get("handle", ""),
                "nome_autor": autor.get("displayName", ""),
                "data": record.get("createdAt", ""),
                "texto": texto,
                "curtidas": p.get("likeCount", 0),
                "reposts": p.get("repostCount", 0),
                "respostas": p.get("replyCount", 0),
                "link": f"https://bsky.app/profile/{autor.get('handle','')}/post/{p.get('uri','').split('/')[-1]}",
            })
        time.sleep(1)

    colunas = ["palavra_busca", "autor", "nome_autor", "data", "texto", "curtidas", "reposts", "respostas", "link"]
    with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(linhas)

    print("-" * 50)
    print(f"Pronto! Total: {len(linhas)} posts salvos em:")
    print(f"{ARQUIVO_CSV}")

if __name__ == "__main__":
    main()
