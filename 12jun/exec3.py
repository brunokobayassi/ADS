#Exercício 3: Calculadora de preço total

while True:
    try:
        nome = str(input("Digite o nome do produto: "))
        quant = int(input("Digite a quantidade do produto: "))
        preco = float(input("Digite o preço do produto"))
        break

    except:
        print("Informação inválida! Tente novamente.")

valor_pagar = quant * preco

print(f"Você comprou {quant} do produto {nome} e o total a pagar é {valor_pagar:.2f}")