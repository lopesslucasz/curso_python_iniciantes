ini = int(input("Digite o número inicial: "))
fim = int(input("Digite o número final: "))
if ini < fim:
    for i in range(ini, fim , 4):
        print(i)
else:
    for i in range(ini, fim , -4):
            print(i)