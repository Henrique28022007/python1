import csv

listaprodutos = [
    ['produto', 'quantidade', 'valor'],
    ['mouse', '10', '29.99'],
    ['teclado', '7', '59.99'],
    ['microfone', '7', '39.99']
]

#escrita
with open('listaprodutos.csv', 'w', newline='') as arquivo:
    csv_writer = csv.writer(arquivo, delimiter=';')

    for produto in listaprodutos:
        csv_writer.writerow(produto)

        print(produto)

#Leitura
with open ('listaprodutos.csv', 'r') as arquivo:
    csv_writer = csv.reader(arquivo, delimiter=';')
    for line in csv_writer:
        print(line)

#Lê o que já existe no arquivo
produtos_existentes = set()

try:
    with open('listaprodutos.csv', 'r') as arquivo:
        reader = csv.reader(arquivo, delimiter=';')
        for linha in reader:
            produtos_existentes.add(tuple(linha))
except FileNotFoundError:
    pass 

with open('lista de produtos.csv', 'a', newline='') as arquivo:
    writer = csv.writer(arquivo, delimiter=';')

    for produto in listaprodutos[1:]: #ignora o cabeçalho
        if tuple(produto) not in produtos_existentes
        writer.writerow(produto)