# Python Fundamentos

Repositório dedicado aos meus estudos dos fundamentos da linguagem Python e à prática de lógica de programação por meio de exercícios.

Grande parte dos exercícios foi desenvolvida durante meus estudos com o curso de Python do [Curso em Vídeo](https://www.cursoemvideo.com/), ministrado pelo professor Gustavo Guanabara.

## Dois exercícios para conhecer o repositório

- [114 · Acesso a um site](exercicios/exercicio-114.py) — trato falhas de conexão e de tempo de espera. O resultado depende da rede e da resposta do site.
- [115 · Cadastro de pessoas](exercicios/exercicio-115/principal.py) — separei o menu, a leitura de números e o acesso ao arquivo em módulos. O programa grava nome e idade e avisa quando encontra uma linha inválida.

No [Financial Ledger](https://github.com/marcosvs11/financial-ledger), apliquei a prática com arquivos e validação de entradas em um programa de controle financeiro com CSV.

## Progresso

Atualmente, o repositório reúne **mais de 90 exercícios**, mantidos em sequência para registrar minha evolução ao longo do aprendizado.

## Objetivo

Reforçar e consolidar os conteúdos estudados em Python por meio de prática constante, resolução de problemas e versionamento do código com Git e GitHub.

## Conteúdos praticados

- Entrada e saída de dados
- Variáveis e tipos de dados
- Operadores
- Manipulação de strings
- Estruturas condicionais
- Estruturas de repetição
- Listas, tuplas e dicionários
- Funções
- Módulos e bibliotecas
- Tratamento de erros com `try` e `except`

## Estrutura

```text
python-fundamentos/
├── exercicios/
│   ├── fundamentos-iniciais.py
│   ├── exercicio-01.py
│   ├── exercicio-02.py
│   ├── ...
│   ├── exercicio-114.py
│   └── exercicio-115/
│       ├── principal.py
│       └── necessarios/
├── recursos/
│   └── audioteste.mp3
├── .gitignore
├── requirements.txt
└── README.md
```

## Exercícios

A pasta [`exercicios`](./exercicios) reúne os códigos desenvolvidos durante meus estudos.

Os arquivos são mantidos em sequência para preservar a progressão dos exercícios e permitir acompanhar minha evolução. Alguns números podem não existir porque a sequência acompanha os exercícios efetivamente realizados durante o curso.

## Como executar

Com Python 3 instalado, clone o repositório e execute o exercício desejado pelo terminal:

```bash
git clone https://github.com/marcosvs11/python-fundamentos.git
cd python-fundamentos
python3 exercicios/exercicio-90.py
```

Para executar os exemplos a partir da raiz do repositório, use um comando por vez.

```bash
python3 exercicios/exercicio-114.py
python3 exercicios/exercicio-115/principal.py
```

O exercício 115 cria ou abre `cadastramento.txt` na pasta de onde você iniciou o programa. Os comandos acima usam a raiz. Se executar dentro de `exercicios/exercicio-115`, o programa usará o arquivo de exemplo já presente nessa pasta. Use apenas dados fictícios e confira o que será enviado antes de fazer commit.

Para conferir o cadastro, escolha 1, informe `Pessoa Exemplo` e `20`, depois escolha 2 para listar e 3 para sair. O arquivo usa o formato `nome;idade`. O programa recusa nomes com ponto e vírgula para manter os dois campos separados.

A maior parte dos exercícios utiliza somente a biblioteca padrão do Python. O exercício que reproduz áudio utiliza `pygame`, disponível em [`requirements.txt`](./requirements.txt):

```bash
python3 -m pip install -r requirements.txt
```

## Recursos

A pasta [`recursos`](./recursos) contém arquivos auxiliares utilizados em alguns exercícios, como o áudio usado em um exercício com `pygame`.

## Tecnologias e ferramentas

- Python
- Git
- GitHub
- Linux
- Visual Studio Code

## Bibliotecas utilizadas

Entre as bibliotecas utilizadas ao longo dos exercícios estão:

- `math`
- `random`
- `time`
- `datetime`
- `pathlib`
- `pygame`

---

**Repositório em constante evolução conforme avanço nos estudos de Python.**
