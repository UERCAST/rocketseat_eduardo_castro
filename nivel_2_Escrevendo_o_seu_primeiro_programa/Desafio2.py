# --- Exercício ---
"""
1. **Pense em uma cor**
Peça para a pessoa pensar em uma cor e, após alguns passos, "adivinhe" a cor escolhida usando uma mensagem divertida!

👉 O que o programa deve fazer:

- Mostrar uma mensagem pedindo para o usuário pensar em uma cor;
- Usar `input()` para pausar entre as etapas do “truque”;
- “Revelar” a cor no final (não precisa acertar de verdade, a graça é a brincadeira!);
- 💡 Dicas:
    - Use `print()` para narrar o que está acontecendo, como se fosse um mágico;
    - Use `input()` só para pausar com frases como “Pronto? Aperte Enter”.
"""

# --- Importar bibliotecas --- 
import os
import sys
import time

# --- Tratamento --- 
sys.stdout.reconfigure(encoding='utf-8')


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_linha():
    print('\n' + '-x' * 30 + '-\n')

limpar_tela()

# --- Introdução do jogo de mágica --- 
    # --- Ato 1 --- 
print('Feche os olhos por um segundo e pense em uma cor bem forte... \n')
input('Aperte ENTER após pensar...')
exibir_linha()

    # --- Ato 2 --- 
print('Atenção, pois um mágico nunca revela o truque! \n')
print('Estou sentindo uma vibração...  \n')
print('... essa cor lembra algo da natureza? \n')
print('Não responda, só se concentre! \n')
time.sleep(5)

    # --- Ato 3 --- 

exibir_linha()
print('A cor que você pensou é...  \n')
print(' ... AZUL! \n')
time.sleep(3)

    # --- Ato Final --- 
print('(Se eu errei, a culpa é da sua conexão mental que estava fraca hoje 😄) \n')

input()

# --- FIM DO CÓDIGO ---