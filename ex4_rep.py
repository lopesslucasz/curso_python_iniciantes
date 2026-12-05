num = int(input("Digite um número: "))
print("Contagem: ", end="")
for i in range(1 , num+1):
    print(f"{i} ", end="")
else:
    print(f"Acabou!")