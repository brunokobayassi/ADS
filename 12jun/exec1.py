#Exercício 1: Soma de números válidos
soma = 0
cont = 0

while cont < 5:
    try:
       print(f"Numero {cont + 1}")
       numero = int(input("Digite um numero inteiro: "))

       soma+=numero
       cont+=1


    except ValueError:
     print("Número inválido!")

print(f"A soma dos números é: {soma}")