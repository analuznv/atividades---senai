def somar(a, b): return a + b
def subtrair(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0: return "Erro!"
    return a / b

while True:
    op = input("Operação (+-*/0): ")
    if op == "0": break
    a = float(input("Num 1: "))
    b = float(input("Num 2: "))

    if op == "+":
        print(f"Resultado : {somar(a,b)}")

    elif op == "-":
        print(f"Resultado: {subtrair(a,b)}")


    elif op == "*":
            print(f"Resultado: {multiplicar(a,b)}")


    elif op == "/":
            print(f"Resultado: {dividir(a,b)}")