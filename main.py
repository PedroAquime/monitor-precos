from scraper import extrair_produto

url = "https://www.terabyteshop.com.br/produto/43748/teclado-mecanico-gamer-redragon-kumara-rgb-switch-brown-abnt2-branco-preto-e-cinza-k552wgl-rgb-pt-brown"

produto = extrair_produto(url)
print(produto)