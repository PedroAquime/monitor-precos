from curl_cffi import requests
import re
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Accept-Language": "pt-BR,pt;q=0.9",
}


def extrair_produto(url):
    resposta = requests.get(url, headers=HEADERS, impersonate="chrome", timeout=15)
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")

    nome = soup.select_one("h1.tit-prod, h1")
    preco_texto = soup.select_one("#valVista p, #valVista")

    preco = None
    if preco_texto:
        texto = preco_texto.get_text(" ", strip=True)
        texto = texto.replace("R$", "").replace(".", "").replace(",", ".").strip()
        preco = float(texto)

    if not preco:
        achado = re.search(r"R\$\s*([\d.]+,\d{2})", resposta.text)
        if achado:
            preco = float(achado.group(1).replace(".", "").replace(",", "."))

    disponivel = "COMPRAR AGORA" in resposta.text

    return {
        "nome": nome.get_text(strip=True) if nome else None,
        "preco": preco,
        "disponivel": disponivel,
        "url": url,
    }