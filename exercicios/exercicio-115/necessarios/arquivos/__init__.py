def arqExiste(nomeArquivo):
    try:
        # O modo 'x' cria o arquivo somente se ele ainda não existir.
        with open(nomeArquivo, 'x', encoding='utf-8'):
            pass
    except FileExistsError:
        print('Arquivo encontrado!')
    else:
        print(f'Arquivo {nomeArquivo} criado com sucesso!')


def addPessoa(nomeArquivo, nome='<desconhecido>', idade=0):
    nome = nome.strip() or '<desconhecido>'
    if ';' in nome or '\n' in nome or '\r' in nome:
        print('Nome inválido. Use uma única linha sem ponto e vírgula.')
        return

    with open(nomeArquivo, 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{nome};{idade}\n')


def mostrarArquivo(nomeArquivo):
    try:
        with open(nomeArquivo, 'r', encoding='utf-8') as arquivo:
            for numero, linha in enumerate(arquivo, start=1):
                campos = linha.strip().split(';')
                if len(campos) != 2 or not campos[0].strip() or not campos[1].strip().isdecimal():
                    print(f'Linha {numero} inválida. Registro ignorado.')
                    continue

                nome, idade = campos
                print(f'{nome.strip():<40}{idade.strip():>3} anos')
    except FileNotFoundError:
        print('Esse arquivo ainda não foi criado. Digite 1 para criar!')
