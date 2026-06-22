#Atividade - 10/06
#Exercicio 1

import math
num1 = float(input("digite o primeiro numero"))
num2 = float(input("digite o segundo numero"))

#Inteiro para cima
print(math.ceil(num1))

#Inteiro para baixo
print(math.floor(num2))

#Exercicio 2

pessoa = {
    "nome": "Henrique Silva Martins Theodoro",
    "salário": "3000",
    "profissão": "Gerente de T.I."
}

print(pessoa)
print(pessoa["nome"])

pessoa["salário"] = "3000"
print(pessoa)


pessoa["profissão"] = "Gerente de T.I."
print(pessoa)

print(pessoa.values)

#Exercicio 3
for n in range(10, 0, -1):
    if n == 7:
        continue #pula o número 7
    if n == 3:
        break   
    print(n)

senha_correta = "1250"
while True:
    senha = input("digite a senha")
    if senha == senha_correta:
        print("Acesso liberado")
        break
    else:
        print("Senha incorreta, tente novamente")