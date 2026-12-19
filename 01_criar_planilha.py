import pandas as pd
# pd.Series(["Notebook" , "Mouse" , "Teclado"])
# pd.DataFrame ({
#     "Produto": ["Notebook" , "Mouse" , "Teclado"],
#     "Preco": [3500 , 80 , 150],
#     "Quantidade": [2 , 10 , 5]
# })
dados = {
    "ID": list(range(0,3)),
    "Produto": ["Notebook" , "Mouse" , "Teclado"],
    "Vendedor": ["Ana" , "Carlos" , "Kamila"],
    "Quantidade": [2 , 10 , 5],
    "Preco": [3500 , 80 , 150],
    "Total": [7000 , 800 , 750]
}
df = pd.DataFrame(dados)
df.to_excel("dados/vendas.xlsx", index=False)