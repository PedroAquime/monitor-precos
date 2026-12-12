from scraper import extrair_produto

urls = [
    "https://www.terabyteshop.com.br/produto/43748/teclado-mecanico-gamer-redragon-kumara-rgb-switch-brown-abnt2-branco-preto-e-cinza-k552wgl-rgb-pt-brown",
    "https://www.terabyteshop.com.br/produto/43747/teclado-mecanico-gamer-redragon-kumara-rgb-switch-brown-abnt2-branco-preto-e-vermelho-k552wlr-rgb-pt-brown",
    "https://www.terabyteshop.com.br/produto/24001/teclado-mecanico-gamer-redragon-kumara-switch-brown-rgb-abnt2-pinkwhite-k552pw-rgb-pt-brown",
]

for url in urls:
    produto = extrair_produto(url)
    print(produto["nome"])
    print(produto["preco"], produto["disponivel"])
    print("---")