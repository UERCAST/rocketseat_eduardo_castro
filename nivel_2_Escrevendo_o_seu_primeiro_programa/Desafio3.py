"""
1. **Criando uma histórica maluca**
Crie um programa que peça ao usuário 6 palavras (ex: lugar, pessoa famosa, objeto, cor, verbo, número) e monte uma pequena historinha engraçada com elas.

👉 O que o programa deve fazer:

- Pedir ao usuário **6 palavras;**
- Usar as palavras para preencher os espaços de uma historinha já pronta;
- Mostrar a história final formatada.

- 💡 Dicas:
    - Use `print()` várias vezes para recolher as informações linha por linha;
    - Guarde cada palavra em uma variável com um nome fácil, como `lugar`, etc.;
    - Use o símbolo `+` ou **f-**strings (`f"texto {variável}"`) para juntar as palavras;
    - Seja criativo! Pode usar emojis, frases engraçadas ou expressões exageradas.
- 🧑‍💻 Exemplo de saída esperada:
    
    > *Um dia, no(a) praia, encontrei o(a) Neymar segurando uma caneca roxa. Ele começou a cantar sem parar, e isso durou por 9 horas!*
    >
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

# --- Mad Libs --- 

    # --- Introdução ---
print('Vamos brincar de Mad Libs? 😄 \n')    
print('Escolha 6 palavras seguindo os critérios citados \n')
print('--- Aperte ENTER quando estiver pronto! ---')
input()
exibir_linha()

    # --- Coleta das palavras ---
Substantivo = input('1ª Palavra - Substantivo: ')
Adjetivo = input('2ª Palavra - Adjetivo: ')
Verbo_no_passado = input('3ª Palavra - Verbo no passado: ')
Lugar = input('4ª Palavra - Lugar: ')
Objeto = input('5ª Palavra - Objeto: ')
Expressao_ou_interjeicao = input('6ª Palavra - Expressão ou interjeição: ')
print()
exibir_linha()

    # --- Pausa para descontrair ---
print('HAHAHAHA muito criativo você em kkkkkk \n')
print('Vamos ver como ficou esta brincadeira! \n')
time.sleep(2)
exibir_linha()

    # --- O grande final ---
print(f'Hoje eu acordei cercado de {Substantivo} e com uma vontade {Adjetivo} de fazer café.')
print(f'No meio do caminho, eu {Verbo_no_passado} sem querer e fui parar dentro de um(a) {Lugar}.')
print(f'Para tentar resolver tudo, usei um(a) {Objeto} como escudo e gritei: "{Expressao_ou_interjeicao}!".')

    # --- FIM DO CÓDIGO ---

input()