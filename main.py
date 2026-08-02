print("=" * 50)
print("      O NOVO COMEÇO DA MINHA PROFISSÃO")
print("=" * 50)

nome = input("Qual seu nome: ")
print(f"Olá, {nome}, Seja bem vindo(a)!")
idade = int(input("Qual sua idade:"))
if idade >= 18:
    print("Acesso permitido! pode usar a calculadora!")
    print("=" * 30)
    print("   ===Calculadora=Python===")
    print("=" * 30)
    num1 = float(input("Digite o primeiro número:"))
    operador = input("Digite a operação (+, -, *, /):")
    num2 = float(input("Digite o segundo número:"))

    if operador == "+":
        resultado = num1 + num2
        print(f"Resultado é {resultado}")
    elif operador == "-":
        resultado = num1 - num2
        print(f"Resultado é {resultado}")
    elif operador == "*":
        resultado = num1 * num2
        print(f"Resultado é {resultado}")
    elif operador == "/":
        if num2 == 0:
            resultado = "Erro! Nao e possivel dividir por 0"
        else:
            resultado = num1 / num2

        print("-" * 30)
        print(f"Resultado é {resultado}")
        print("-" * 30)
else:
    print("Você é menor de idade, vai dormir!!!")
