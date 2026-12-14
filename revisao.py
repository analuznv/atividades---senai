nome = "Ana"    #string
idade = 20      #int
nota = 9.8      #float
aprovado = True #bool

print(f"nome: {nome}, idade: {idade}, nota: {nota}, Situação: {aprovado}")
x = 1
x = x + 2
x += 2

if nota >= 6:
    print("Aprovado")
elif nota >= 4:
    print ("Recuperação")
else: 
    print("Reprovado")

for i in range (1,11):
    if i == 5:
        continue #pulando uma iteração com o CONTINUE
    print(f"5 X {i} = {5*i}")

soma = 0
while True: #laço de repetição infinito
   n = int(input("Digite o valor para somar: "))
   soma += n
   print("Soma total: ",soma)
   if soma >= 100:
       break #finalizando o laço com o comando BREAK