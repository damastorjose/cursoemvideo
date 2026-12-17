# Crie um código em Python que teste se o site pudim está acessível pelo computador usado.


import ssl
import urllib.request

try:
    url = 'https://pudim.com.br'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    contexto = ssl._create_unverified_context()
    site = urllib.request.urlopen(req, context=contexto)

except urllib.error.URLError:
    print('\033[31mO site Pudim não está acessível no momento.\033[m')
else:
    print('\033[32mConsegui acessar o site Pudim com sucesso!\033[m')