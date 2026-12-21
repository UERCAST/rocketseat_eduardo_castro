"""
1. **Meu crachá de programador(a)**
Peça o nome, idade, linguagem favorita e um emoji que representa a pessoa. 
Depois, mostre tudo formatado como se fosse um crachá de evento tech.

👉 O que o programa deve fazer:

- Pedir o nome e todas as outras informações da pessoa com `input()`;
- Exibir essas informações de forma organizada, com um “título” e moldura visual;
- 💡 Dicas:
  - Use `print()` várias vezes para recolher as informações linha por linha;
  - Use `"_ _ _ _ _"` ou `"-------------"` para criar o topo e base do crachá;
  - Você pode usar emojis (copiando e colando).
"""

# --- importar bibliotecas --- 
import os
import sys

# --- tratamento --- 
sys.stdout.reconfigure(encoding='utf-8')

barra = '\033[95m┃\033[0m'  # Barra grossa e roxa


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_linha_topo():
    print(f'\n{barra}  ' + '=' * 30)
    print(f'{barra}')


def exibir_linha_rodape():
    print(f'{barra}')
    print(f'{barra}  ' + '=' * 30 + '\n')


def centralizar(texto, largura=30):
    return f'{barra}  {str(texto):^{largura}}'


limpar_tela()

# --- confecção do crachá --- 

    # --- coleta de dados do dev ---
print('Bem-vindo ao seu primeiro dia de trabalho na Castro Dev!\n')
print('Para imprimir seu crachá, nos forneça os dados a seguir:\n')

nome = input('Nome: ')

while True:
    try:
        idade = int(input('Idade: '))
        if idade < 0 or idade > 120: 
            print('Por favor, digite uma idade válida (entre 0 e 120).')
            continue
        break
    except ValueError:
        print('Entrada inválida! Digite apenas números inteiros para a idade.')

cargo = input('Cargo: ')
linguagem_favorita = input('Linguagem Favorita: ')
emoji = input('Emoji que te representa (dica: aperte Windows + . ): ')

    # --- impressão do crachá ---
limpar_tela()
exibir_linha_topo()
print(centralizar('👨‍💻 Crachá do Dev'))
print(barra)
print(centralizar('Nome'))
print(centralizar(nome))
print(barra)
print(centralizar('Idade'))
print(centralizar(idade))
print(barra)
print(centralizar('Cargo'))
print(centralizar(cargo))
print(barra)
print(centralizar('Linguagem Favorita'))
print(centralizar(linguagem_favorita))
print(barra)
print(centralizar('Emoji'))
print(centralizar(emoji))
exibir_linha_rodape()

input('Aperte ENTER para sair...')