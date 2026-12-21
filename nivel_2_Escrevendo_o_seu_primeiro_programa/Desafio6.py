"""
1. **Quiz de perguntas e respostas**
Crie um jogo de perguntas com pontuação.

👉 O que o programa deve fazer:

- Guardar uma lista de perguntas com as respectivas respostas;
- Mostrar uma pergunta por vez e esperar a resposta do jogador;
- Verificar se a resposta está correta;
- Somar +1 ponto a cada acerto;
- No final, mostrar uma mensagem com a pontuação total.
- 💡 Dicas:
    - Use uma **lista de listas** com a estrutura `["pergunta", "resposta"]`;
    - Use um **laço** `for` para percorrer todas as perguntas;
    - Compare a resposta com a correta usando `lower()`;
    - Crie uma **variável** `acertos` que começa em 0 e vai aumentando a cada acerto.
"""

# --- Importar bibliotecas --- 
import os
import sys
import time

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

acertos = 0
def acerto():
    global acertos
    acertos += 1

limpar_tela()

# --- Quiz de Perguntas e Respostas --- 

    # --- Topo ---
exibir_linha_topo()
print(barra)
print(f'{barra}  🎯 Bem-vindo ao quiz sobre Python!')
print(barra)
input(f'{barra}  Aperte enter para continuar...')
print(barra)

    # --- Explicando o método ---

exibir_linha_meio()
print(barra)
print(f'{barra}  Vamos testar o seu conhecimento 🧠 em 3 perguntas sobre Python')
print(barra)

    # --- Estrutura de dados ---
perguntas_e_respostas = [
    ['1 - Qual o comando mostra algo na tela em Python' , 'print'],
    ['2 - Qual a estrutura usamos para repetir um bloco de código várias vezes', 'for'],
    ['3 - Qual tipo de dado guarda números inteiros', 'int' ],
]

    # --- Iniciando Dinâmica ---

for pergunta, respos_correta in perguntas_e_respostas:
    resposta_user = input(f'{barra} {pergunta}? Resposta: ').strip().lower()

    if resposta_user == respos_correta.lower():
        print(f'{barra} ✅ Acertou! \n{barra}')
        acerto()
    else:
        print(f'{barra} ❌ Errou! A resposta certa era: {respos_correta} \n{barra}')

    # --- Pontuação ---
exibir_linha_meio()
print(barra)
print(f'{barra}  Fim de jogo! \n{barra}')
print(f'{barra}  Você acertou {acertos} de {len(perguntas_e_respostas)} perguntas!')
print(barra)
exibir_linha_rodape()

input()