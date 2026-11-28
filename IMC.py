peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso / altura ** 2
classe = ""
if peso >= 0 and altura >= 0:
    if imc < 18.5:
        classe = "Baixo peso"
    elif imc <= 24.9:
        classe = "Peso normal"
    elif imc <= 29.9:
        classe = "Sobrepeso"
    elif imc <= 34.9:
        classe = "Obesidade grau 1"
    elif imc <= 39.9:
        classe = "Obesidade grau 2"
    else:
        classe = "Obesidade grau 3"
    print(f"IMC: {imc:.2f} - {classe}")
else:
    print("Altura ou peso inválidos!")