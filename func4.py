def media(med):
    med = med / 5
    print(f"A média é: {med}")
soma = 0
for i in range (1 , 6):
    num = int(input(f"Informe o {i}º número: "))
    soma += num
media(soma)