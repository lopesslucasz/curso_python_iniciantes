#from func4 import * -> * importa todas as funções do arquivo selecionado (func4)
def calcular_media(n1,n2,n3,n4,n5) -> float:
    media = (n1+n2+n3+n4+n5) / 5
    return media
num1 = 10
num2 = 11
num3 = 5
num4 = 13
num5 = 17
print(calcular_media(num1,num2,num3,num4,num5))
sei_la = 14 * calcular_media(num1,num2,num3,num4,num5)
print(sei_la)