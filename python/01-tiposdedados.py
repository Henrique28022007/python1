#comentário em uma linha

'''comentários: auxiliam a deixar "anotações" no código fonte'''



#concatenação
print('Boas vindas a aula de' + 'Python!')

#interpolação
print('Olá {}' . format(input('qual o seu nome? ')))

#tipos de dados em python - números (int, float, complex)
# Inteiro
idade = 19
print(idade)

# Decimal (float)
altura = 1.83
print(altura)

# Números Complexos
numero_complexo = 2 + 3
print(numero_complexo)


'''Python não tem constantes verdadeiras, mas usamos uma convenção para indicar que um valor não deve ser alterado
'''
PI = 3.14159
Gravidade = 9.8

print ("O valor de PI é", PI , "/No valor de gravidade é", Gravidade)


#texto(Str)
nome = "Henrique Silva"
print(nome)

#booleano(bool)
ativo = True
print(ativo)

logado = False
print (logado)

#nenhum valor (nonetype)
valor = None
print(valor)

#lista (List) mutável
frutas = ["maçã, banana, uva"]
print(frutas)

#tuplas(tuple) imutável
cores = ("vermelho", "azul", "verde")
print(cores)

#conjunto(set)
numeros = {1, 2, 3, 4}
print(numeros)

# dicionário = dict
# temos por chave-valor
# número inteiro não tem"

# Dicionário(dict) -> pares chave-valor
pessoa = {
    "nome": "Henrique",
    "idade": 19
}
print(pessoa)