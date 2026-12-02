while True:
    print("Selecione sua opcao:")
    print("1. Soma")
    print("2. Subtracao")
    print("3. Divisao")
    print("4. Multiplicacao")
    print("0. Sair")

    opcao = int(input("Digite a opcao desejada: "))

    if opcao == 0:
        print("Encerrando o programa...")
        break

    if opcao not in (1, 2, 3, 4):
        print("Opcao invalida.\n")
        continue

    num1 = int(input("Digite o primeiro numero: "))
    num2 = int(input("Digite o segundo numero: "))

    if opcao == 1:
        soma = num1 + num2
        print(f"Resultado: {soma}\n")

    elif opcao == 2:
        sub = num1 - num2
        print(f"Resultado: {sub}\n")

    elif opcao == 3:
        if num2 != 0:
            div = num1 / num2
            print(f"Resultado: {div}\n")
        else:
            print("Erro: nao e possivel dividir por zero.\n")

    elif opcao == 4:
        multi = num1 * num2
        print(f"Resultado: {multi}\n")