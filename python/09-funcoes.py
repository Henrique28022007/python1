print("funções")
#função de saudação
def saudacao():
    print("olá, tudo bem?")
#saudacao
saudacao()

# função com passagem de parâmetro > neste caso ficara "Olá, Henrique"
def saudacao(nome):
    print("Olá,", nome)
# acessando a função
saudacao("Henrique")

print("função:com return/retorno")
#função de retorno > return
def soma(a,b): #a, b não são parametros
    return a + b
# chamar a função
resultado = soma(5,3)
print(resultado)

#def descontoA (valor1, desc)
    # return

 #try - tenta executar o código
 #except - executa se ocorrer um erro 
try: # - tenta executar o código
    numero = int(input("Digite um número"))
    print(numero)
except: # - executa se ocorrer um erro
    print("você digitou algo inválido")

    resultado = soma(5,3)
    print(resultado)

    #Exemplo com tratamento de erro
    try:
        numero = int(input("Digite um número: "))
        print(numero)
    except:
        print("Você digitou algo inválido!")

#try e except usando else e finally juntos
print("try e except usando else e finally juntos")
try:
   numero = int(input("digite um número: "))
except ValueError:
    print("Erro: entrada inválida")
else:
    print("você digitou", numero)
finally:
    print("programa finalizado")

#exemplo de função com try e except
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
      return "Erro divisão por zero"

print(dividir(10, 2))
print(dividir(23, 0))

#com input - entrada de usuário
a = float(input("Digite o primeiro número"))
b = float(input("Digite o segundo número"))
print(dividir(a, b))

