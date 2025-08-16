# Exercício 2: Validação de idade

while True:
    try: 
        idade = int(input("Digite sua idade: "))
        break
    except ValueError:
        print("Idade inválida! Tente novamente.")

print(f"Sua idade é {idade} anos!")
