#loop for
for i in range (1,6):
    print(i)

frutas = ["maçã", "banana", "uva"]
for fruta in frutas:
    print(fruta)

#loop for com continue (pula o 5)
for j in range(1, 11):
    if j == 5:
        continue
    print(j)

#loop for com break (para no 4)
for m in range(1, 11):
    if m == 5:
        break
    print(m)

print("n")
# usando o continue e break juntos
for n in range(1, 11):
    if n == 5:
        continue #pula o número 5

    if n == 8:
        break #para o loop quando chegar no 8

    print(n)

#while
contador = 1
while contador <= 5:
    print(contador)    
    contador += 1 #incremento


texto = ""

while texto != "sair":
    texto = input("Digite algo(ou 'sair' para parar): ")

#não devemos fazer - loop infinito
   
while True:
    try:
        n = int(input("Digite um número: "))
        print(n) # qualquer o nuemro na memoria
        break # pausa
    except ValueError:
        if input("Tentar novamente? (s/n): ").lower() != 's':
            break