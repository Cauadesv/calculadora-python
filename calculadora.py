#Calculadora

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro!\n 0 Não pode ser dividido."
    return a / b

def mostrar_menu():
    print("\n  CALCULADORA  ")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    
while True:
    mostrar_menu()

    escolha = input("Escolha uma opção:")

    if escolha == "0":
        print("Saindo...")
        break

    if escolha not in ["1","2","3","4"]:
        print("Opção invalida!\nDigite outro número.")
        continue

    try:
        num1 = float(input("Digite um número: "))
        num2 = float(input("Digite outro número: "))
    except ValueError:
        print("Erro!\n Digite apenas números.")
        continue
            

    if escolha == "1":
        resultado = somar(num1, num2)
             
    elif escolha == "2":
        resultado = subtrair(num1, num2)

    elif escolha == "3":
        resultado = multiplicar(num1, num2)
            
    elif escolha == "4":
        resultado = divisao(num1, num2)
            
    print(f"Resultado: {resultado}")


            




    
        
