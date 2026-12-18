# usar input print, int() float() str() if elif else e um while

# variavel da resposta de repeticao
continuar = "s"
resultado = 0

# Inicio do programa
while continuar == "s":
    print("""
=== CALCULADORA ===
    1 - Adição
    2 - Subtração
    3 - Multiplicação
    4 - Divisão
    """)

# escolhe a operacao
    opcao = int(input("Digite o numero da operação desejada: "))

        # recebe dois numeros

    num1 = (input("Digite o primeiro numero: "))
    num2 = (input("Digite o segundo numero: "))

# realizando operacao de soma
    if opcao == 1:
        resultado = int(num1) + int(num2)
        print("Resultado: " , resultado)
        continuar = input("Deseja fazer outra operação? (s/n): ")

# realizando operacao de subtracao
    if opcao == 2:
        resultado = int(num1) - int(num2)
        print("Resultado: " , resultado)
        continuar = input("Deseja fazer outra operação? (s/n): ")

# realizando operacao de multiplicacao
    if opcao == 3:
        resultado = int(num1) * int(num2)
        print("Resultado: " , resultado)
        continuar = input("Deseja fazer outra operação? (s/n): ")

# realizando operacao de divisao
    if opcao == 4:
        if num2 == 0:
            print("Não é possível dividir por zero.")
            continuar = input("Deseja fazer outra operação? (s/n): ")
        else:
            resultado = float(num1) // float(num2)
            print("Resultado: " , resultado)
            continuar = input("Deseja fazer outra operação? (s/n): ")

    if opcao not in (1,2,3,4):
            print("Operação inválida.")
            continuar = input("Deseja fazer outra operação? (s/n): ")

# repete = n
print("Calculadora encerrada.")
    
