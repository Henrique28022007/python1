#Listas
frutas = ["maçã" , "banana" , "uva" , "melão" , "melancia"]
print(frutas)

# ver primeiro elemento da lista
print (frutas[2])

# retornando demais elementos no seu index
print(frutas[3])
print(frutas[4])

# modificando elementos da posição 3 uva por limão
frutas[3] = "uva"
print(frutas)
# append > ele adiciona um elemento na lista
frutas.append("goiaba")
print(frutas)

# remove > remove um valor/ocorrência da lista
frutas.remove("banana")
print(frutas)

# tamanho da lista
numeros = [1, 2, 3, 4, 5]
print(len(numeros))
#metodo len = faz a contagem de quantos itens tem na lista no caso e números

#ordenar
numeros.sort()
print(numeros)

#inverter
numeros.reverse()
print(numeros)

#verificar se existe
print(2 in numeros)

#adicionando vários elementos
numeros = [10, 20, 30] + numeros
print(numeros)

# percorrer com for = laço
for n in numeros: 
    print(n)