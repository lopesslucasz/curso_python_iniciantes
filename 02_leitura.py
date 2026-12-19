import pandas as pd
df = pd.read_excel("dados/vendas.xlsx")
#print(df.head())
# linhas , colunas = df.shape
# df.info()
# df["Produto"]
# df[["Produto" , "Preco"]]
# print(df.loc[0 , "Produto"])
# print(df.iloc[0 , 1])
# maior_preco = df.loc[df["Preco"] > 500]
# print(f"Os maiores preços são: \n {maior_preco}")
nova_venda = pd.DataFrame([{
    "ID": df["ID"].max() + 1,
    "Produto": "Notebook Gamer",
    "Preco": 5500,
    "Quantidade": 25,
    "Vendedor": "Vivi"
}])
# editado = df.copy()
# editado["Status"] = "Concluido"
# editado["Total"] = editado["Quantidade"] * editado["Preco"]
# editado.loc[0 , "Preco"] = 3800
# editado.loc[editado["Produto"] == "Mouse" , "Preco"] = 100
nova_venda["Total"] = nova_venda["Preco"] * nova_venda["Quantidade"]
df = pd.concat([df , nova_venda] , ignore_index = True)
df.to_excel("dados/vendas_novas2.xlsx", index=False)
print(df)