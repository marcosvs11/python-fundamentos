from urllib.error import URLError
from urllib.request import Request, urlopen

pedido = Request('http://www.pudim.com.br', headers={'User-Agent': 'Mozilla/5.0'})

try:
    with urlopen(pedido, timeout=5):
        print('Acesso com sucesso!')
except TimeoutError:
    print('Tempo de espera esgotado!')
except URLError as erro:
    if isinstance(erro.reason, TimeoutError):
        print('Tempo de espera esgotado!')
    else:
        print('O site desejado não está disponível!')
