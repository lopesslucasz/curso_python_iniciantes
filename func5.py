#def vogal(msg):
#    for letras in msg:
#        print(letras)
#    return int(letras)
#nome = input("Digite uma mensagem: ")
#mensagem = vogal(nome)
#print(mensagem)

def contar_vogais(msg):
    vogais = "aeiouAEIOU"
    cont = 0
    for letra in msg:
        if letra in vogais:
            cont += 1
    return cont
mensagem = input("Digite uma mensagem: ")
print(contar_vogais(mensagem))