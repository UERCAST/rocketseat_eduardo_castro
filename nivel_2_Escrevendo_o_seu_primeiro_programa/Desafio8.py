"""
8. Caça ao tesouro espacial
Um tesouro está escondido em um planeta misterioso. Ele está em alguma linha e
coluna de um mapa 3x3 (índices de 0 a 2). Você tem 5 chances para tentar
adivinhar onde ele está!
"""

# --- Importar Bibliotecas ---
import os
import sys

# --- Tratamento ---
sys.stdout.reconfigure(encoding='utf-8')
cor = '\033[38;2;7;160;195m'
reset = '\033[0m'
barra = f'{cor}┃{reset}'  # Barra vertical grossa azul/ciano

# --- Funções ---
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_linha_topo():
    print(f'{cor}┏' + '━' * 60 + f'{reset}')

def exibir_linha_meio():
    print(f'{cor}┣' + '━' * 60 + f'{reset}')

def exibir_linha_rodape():
    print(f'{cor}┗' + '━' * 60 + f'{reset}')

def exibir_tabuleiro(tabuleiro):
    print(f'{barra}      Col 0   Col 1   Col 2')
    for indice, linha in enumerate(tabuleiro):
        celulas = '   '.join(linha)
        print(f'{barra}  L{indice}    {celulas}')

def ler_coordenada(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print(f'{barra}  ⚠️ Digite um número inteiro válido (0, 1 ou 2).')

limpar_tela()

# --- Configuração do jogo ---
TAMANHO = 3
limite_tentativas = 5
vazio = '·'
tesouro_icone = '💎'
erro_icone = 'X'

linha_tesouro = 1
coluna_tesouro = 2

tabuleiro = [[vazio for _ in range(TAMANHO)] for _ in range(TAMANHO)]
acertou = False

# --- Topo ---
exibir_linha_topo()
print(
    f'{barra}\n'
    f'{barra}  🛸 Caça ao tesouro espacial!\n'
    f'{barra}\n'
    f'{barra}  Um tesouro está escondido em um planeta misterioso.\n'
    f'{barra}  Ele está em um mapa 3x3 (linhas e colunas de 0 a 2).\n'
    f'{barra}  Você tem {limite_tentativas} chances para encontrar o {tesouro_icone}!\n'
    f'{barra}'
)

# --- Loop de tentativas ---
for rodada in range(1, limite_tentativas + 1):
    exibir_linha_meio()
    print(f'{barra}\n{barra}  Tentativa {rodada} de {limite_tentativas}\n{barra}')
    exibir_tabuleiro(tabuleiro)
    print(barra)

    linha = ler_coordenada(f'{barra}  Linha (0 a 2): ')
    coluna = ler_coordenada(f'{barra}  Coluna (0 a 2): ')

    if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
        print(f'{barra}  ⚠️ Posição inválida! Use valores entre 0 e 2.')
        continue

    celula_atual = tabuleiro[linha][coluna]
    if celula_atual != vazio:
        print(f'{barra}  🔁 Você já tentou a posição ({linha}, {coluna})!')
        continue

    if linha == linha_tesouro and coluna == coluna_tesouro:
        tabuleiro[linha][coluna] = tesouro_icone
        acertou = True
        print(
            f'{barra}\n'
            f'{barra}  🎉 ACERTOU! Tesouro encontrado em ({linha}, {coluna})!\n'
            f'{barra}'
        )
        exibir_tabuleiro(tabuleiro)
        break

    tabuleiro[linha][coluna] = erro_icone
    print(f'{barra}  ❌ Nada aqui em ({linha}, {coluna})... marcado com {erro_icone}.')

# --- Encerramento ---
exibir_linha_meio()
print(barra)
if not acertou:
    tabuleiro[linha_tesouro][coluna_tesouro] = tesouro_icone
    print(
        f'{barra}  💀 Fim das tentativas! O tesouro estava em '
        f'linha {linha_tesouro}, coluna {coluna_tesouro}.\n'
        f'{barra}'
    )
    exibir_tabuleiro(tabuleiro)
    print(barra)
else:
    print(f'{barra}  🏆 Missão cumprida! Mapa final salvo.\n{barra}')

exibir_linha_rodape()
input('\nPressione ENTER para sair...')