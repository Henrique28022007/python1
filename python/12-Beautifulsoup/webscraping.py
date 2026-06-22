#requisição
import requests

#biblioteca que transforma em objeto python
from bs4 import BeautifulSoup

pagina = requests.get('https://quotes.toscrape.com/')

dados_pagina = BeautifulSoup(pagina.text, 'html.parser')

#(print(dados_pagina.prettify()))
''''''
todas_frasesrapida = dados_pagina.find_all('div', class_="quote")

for div in todas_frasesrapida:
    print(div.text)

    texto = div.find('span', class_="text").text
    print(texto)
''''''