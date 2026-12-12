def par_impar(N):
    if N % 2 == 0:
        return True
    else:
        return False
num = int(input("Informe um número: "))
print(par_impar(num))