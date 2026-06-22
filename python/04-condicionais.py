numero = int(input ('informe um número'))

resultado = int(numero % 2)

print('Se o resultado for 0 é par e se for 1 é impar, o resultado é:', resultado)
input('Digite ENTER para continuar')

 #if usado para tomar decisao = se for sim
 #else se for não
if resultado == 0:
   resultado = '0 número é par'
else:
    resultado = '0 número é impar'
print(resultado)

input('Digite ENTER para continuar')
from os import system, name
system('cls') if(name == 'nt') else system ('clear')

# Entrada da nota
nota = float(input("Digite a nota do estudante: "))

# Verificação da situação
if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")

