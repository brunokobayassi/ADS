#1. Cadastro de números(lista)

lista = []
cont = 0

while cont < 5:
    try:
        numero = int(input(f"Digite o numero {cont+1}"))
        lista.append(numero)
        cont +=1

    except:
        print("Erro ao executar programa")

print(f"A soma é {sum(lista)}, o maior número é {max(lista)} e o menor é {min(lista)}.")
