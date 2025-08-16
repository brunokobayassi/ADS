numeros = []
positivos = []
negativos = []

for i in range(7):
    try:
        numero = float(input(f"Digite o número{i+1}: "))
        numeros.append(numero)

        if numero >=0:
            positivos.append(numero)

        else:
            negativos.append(numero)
            
    except ValueError:
        print("Numero inválido!")

print(f"Os números positivos são:{positivos}")
print(f"Os números negativos são: {negativos}")

if positivos:
    media = sum(positivos)/len(positivos)

    print(f"A média dos positivos é: {media}")

else:
    print("Nenhum número positivo digitado!")