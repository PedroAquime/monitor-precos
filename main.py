from scraper import extrair_produto
from db import conectar, salvar_produto, ultimo_preco

urls = [
    "https://www.terabyteshop.com.br/produto/43748/teclado-mecanico-gamer-redragon-kumara-rgb-switch-brown-abnt2-branco-preto-e-cinza-k552wgl-rgb-pt-brown",
    "https://www.terabyteshop.com.br/produto/43747/teclado-mecanico-gamer-redragon-kumara-rgb-switch-brown-abnt2-branco-preto-e-vermelho-k552wlr-rgb-pt-brown",
    "https://www.terabyteshop.com.br/produto/24001/teclado-mecanico-gamer-redragon-kumara-switch-brown-rgb-abnt2-pinkwhite-k552pw-rgb-pt-brown",
]

conexao = conectar()

for url in urls:
    produto = extrair_produto(url)
    anterior = ultimo_preco(conexao, url)
    if anterior is None:
        print("Primeira coleta:", produto["nome"], produto["preco"])
    elif produto["preco"] < anterior:
        print("CAIU!", produto["nome"], "de", anterior, "para", produto["preco"])
    elif produto["preco"] > anterior:
        print("Subiu:", produto["nome"], "de", anterior, "para", produto["preco"])
    else:
        print("Sem mudança:", produto["nome"], produto["preco"])
    salvar_produto(conexao, produto)
    print(produto["nome"], produto["preco"], produto["disponivel"])

conexao.close()
print("Salvo no banco precos.db")