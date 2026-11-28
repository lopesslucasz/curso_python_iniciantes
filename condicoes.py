ano_atual = 2026
nome = input("Digite o seu nome: ")
ano_nascimento = int(input(f"Olá, {nome}, digite o ano que você nasceu: "))
print(type(ano_nascimento))
#print(type(ano_nascimento))
idade = ano_atual - ano_nascimento
print(f"Olá, {nome}, você tem {idade} anos de vida !!")
if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")