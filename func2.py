def saudar_aniversario(nome , nasc):
    ano_atual = 2026
    idade = ano_atual - nasc
    print(f"Feliz aniversário {nome}! Você tem {idade} anos!")
aniversariante = input("Digite o nome do aniversariante: ")
nasc_aniversariante = int(input("Digite seu ano de nascimento: "))
saudar_aniversario(aniversariante , nasc_aniversariante)