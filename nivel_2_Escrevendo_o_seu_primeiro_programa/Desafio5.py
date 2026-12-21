"""
1. **Oráculo da sabedoria Python**
Neste exercício, você vai criar um assistente que responde perguntas de programação!

👉 O que o programa deve fazer:

- Pedir que o usuário digite um assunto da programação, pode já colocar na pergunta;
- Verificar qual assunto foi digitado;
- Exibir uma resposta personalizada com base no tema;
- Caso o tema não esteja previsto, o Oráculo responde que ainda está aprendendo.
- 💡 Dicas:
    - Use `match case` na estrutura;
    - Cada `case` representa uma possível resposta;
    - Lembre-se do `case _:` para tratar temas não reconhecidos.
"""

# --- Importar bibliotecas --- 
import os
import sys
import time

# --- Tratamento --- 
sys.stdout.reconfigure(encoding='utf-8')
roxo = '\033[95m'
reset = '\033[0m'
barra = f'{roxo}┃{reset}'  # Barra vertical grossa e roxa


# --- Funções --- 
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_linha_topo():
    print(f'{roxo}┏' + '━' * 5 + f'{reset}')


def exibir_linha_meio():
    print(f'{roxo}┣' + '━' * 5 + f'{reset}')


def exibir_linha_rodape():
    print(f'{roxo}┗' + '━' * 5 + f'{reset}')


limpar_tela()

# --- Oráculo da sabedoria --- 

    # --- Topo ---
exibir_linha_topo()
print(barra)
print(f'{barra}  🔮 Bem-vindo ao Oráculo da Sabedoria Python!')
print(barra)
print(f'{barra}  Temas disponíveis: python, variaveis, funcoes, loops, listas')
print(barra)

tema = input(f'{barra}  Sobre qual assunto você quer perguntar? ').strip().lower()

print(barra)
print(f'{barra}  Consultando os astros do código...')
time.sleep(1)
print(barra)

match tema:
    case 'python':
        print(f'{barra}  🐍 Python é uma linguagem simples, poderosa e ótima para começar!')
    case 'variaveis' | 'variáveis':
        print(f'{barra}  📦 Variáveis são caixinhas onde guardamos informações na memória.')
    case 'funcoes' | 'funções':
        print(f'{barra}  🛠️ Funções evitam repetir código: você escreve uma vez e chama quando precisar.')
    case 'loops':
        print(f'{barra}  🔁 Loops (for/while) servem para repetir tarefas automaticamente.')
    case 'listas':
        print(f'{barra}  📋 Listas guardam vários valores em uma única variável, dentro de colchetes [].')
    case _:
        print(f'{barra}  🤔 Hmmm... ainda estou aprendendo sobre "{tema}". Tente outro tema!')

print(barra)
input(f'{barra}  Aperte ENTER para finalizar... ')
print(barra)
print(f'{barra}  Programa finalizado!')
print(barra)

    # --- Rodapé ---
exibir_linha_meio()
print(barra)
print(f'{barra}  Developed by:')
print(f'{barra}  Eduardo da Rocha Castro')
print(barra)
print(f'{barra}  e-mail:')
print(f'{barra}  castro.du@gmail.com')
print(barra)
print(f'{barra}  Contact:')
print(f'{barra}  (24)999183182')
print(barra)
exibir_linha_rodape()