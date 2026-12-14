#atividade 1 
numero = int(input("Digite um número: "))
if numero % 2 == 0:
    print(f"O número é par")
else: 
    print(f"O número é ímpar")

#atividade 2 
for numero in range(3, 51, 3):
    print(numero)

for numero in range(1, 51):
    if numero % 3 == 0:
        print(numero)

#atividade 3
n1 = float(input("Digite a 1ª nota: "))
n2 = float(input("Digite a 2ª nota: "))
n3 = float(input("Digite a 3ª nota: "))
n4 = float(input("Digite a 4ª nota: "))


media = (n1 + n2 + n3 + n4) / 4
print(f"Média: {media:.2f}")


if media >= 7:
    print("Situação: Aprovado")
elif media >= 5:
    print("Situação: Em recuperação")
else:
    print("Situação: Reprovado")