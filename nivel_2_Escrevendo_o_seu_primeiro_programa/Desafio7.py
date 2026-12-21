"""
1. **Número secreto**
Escolha um número fixo e peça para o usuário tentar adivinhar até acertar (de verdade).

👉 O que o programa deve fazer:

- Pedir para o jogador digitar um número;
- Repetir essa pergunta até ele acertar o número secreto;
- Contar quantas tentativas ele fez;
- Mostrar uma mensagem de parabéns e quantas tentativas ele fez até acertar.
- 💡 Dicas:
    - Use uma variável para guardar o número secreto;
    - Use um laço ****`while` para repetir o processo enquanto o jogador não acertar;
    - Crie uma variável ****`tentativas` e incremente ela com `+1` a cada tentativa errada;
    - Use o comando `input()` para receber o chute do jogador;
    - Compare o chute com o número secreto usando `if`.
"""

# --- Importar Bibliotecas ---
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

limpar_tela()

# --- Número Secreto ---
numero_secreto = 5
limite_tentativas = 5
valor_minimo = 1
valor_maximo = 6

# --- Topo ---
exibir_linha_topo()
print(barra)
print(f'{barra}  🎯 Bem-vindo ao jogo de adivinhação!')
print(barra)
print(
    f'{barra}  💭 Em 2 segundos vou pensar em um número inteiro '
    f'de {valor_minimo} a {valor_maximo}...'
)
print(barra)

segundo = 1
while segundo <= 2:
    rotulo = 'segundo' if segundo == 1 else 'segundos'
    print(f'{barra}  {segundo} {rotulo}...')
    time.sleep(1)
    segundo += 1

# --- Início das tentativas ---
tentativa = 0
acertou = False

while tentativa < limite_tentativas:
    print(barra)
    exibir_linha_meio()
    print(barra)

    tentativa += 1
    restantes = limite_tentativas - tentativa

    if tentativa == 1:
        print(
            f'{barra}  🎯 Que comecem os jogos!\n'
            f'{barra}  Você tem {limite_tentativas} tentativas para ler a minha mente.\n'
            f'{barra}'
        )
        prompt = f'{barra}  Qual o seu primeiro chute ({valor_minimo}-{valor_maximo})? '
    else:
        prompt = (
            f'{barra}  Tentativa {tentativa}/{limite_tentativas} '
            f'({valor_minimo}-{valor_maximo}) — qual o seu chute? '
        )

    try:
        chute = int(input(prompt))
    except ValueError:
        print(f'{barra}  ⚠️ Isso não é um número inteiro! Essa rodada contou mesmo assim.')
        chute = None

    if chute is not None and not (valor_minimo <= chute <= valor_maximo):
        print(
            f'{barra}  ⚠️ Chute fora do intervalo ({valor_minimo} a {valor_maximo})! '
            f'Essa rodada contou mesmo assim.'
        )

    if chute == numero_secreto:
        acertou = True
        print(
            f'{barra}\n'
            f'{barra}  🕵️‍♂️ OPA! ACERTOU?!\n'
            f'{barra}  Ou você é um gênio da leitura mental ou deu uma olhada no código-fonte...\n'
            f'{barra}  Parabéns! Você acertou em {tentativa} tentativa(s)!'
        )
        break

    if chute is not None and valor_minimo <= chute <= valor_maximo:
        dica = 'maior' if chute < numero_secreto else 'menor'
        print(f'{barra}  💡 Dica: o número secreto é {dica} que {chute}.')

    match tentativa:
        case 1:
            print(
                f'{barra}  😊 Relaxa, você ainda tem {restantes} chances!\n'
                f'{barra}  Foi só o aquecimento.'
            )
        case 2:
            print(f'{barra}  😏 Passou longe... Mas tá tudo bem, ainda restam {restantes} tentativas.')
        case 3:
            print(f'{barra}  🤨 Opa, já foi mais da metade! Pensa com calma, restam {restantes}.')
        case 4:
            print(f'{barra}  🚨 ATENÇÃO! ÚLTIMA CHANCE! O sistema já está com o dedo no botão de Game Over...')
        case 5:
            print(f'{barra}  💀 GAME OVER! Você esgotou todas as tentativas e o número era {numero_secreto}!')

# --- Encerramento ---
print(barra)
exibir_linha_rodape()

if not acertou:
    print(f'\nMelhor sorte na próxima! Total de tentativas: {tentativa}.')

input('\nPressione ENTER para sair...')