import os
import sys

sys.stdout.reconfigure(encoding='utf-8')


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_linha():
    print('\n' + '-x' * 30 + '-\n')


def mostrar_historico(lista_numeros):
    if not lista_numeros:
        print('Esta será sua primeira tentativa 😄\n')
    else:
        numeros_formatados = ', '.join(map(str, sorted(lista_numeros)))
        print(f'Você já tentou os números: {numeros_formatados}\n')


def pedir_palpite(adivinhador, pensador, lista_numeros):
    while True:
        try:
            exibir_linha()
            mostrar_historico(lista_numeros)
            palpite = int(input(f'{adivinhador}, qual foi o número que {pensador} pensou? '))

            if 1 <= palpite <= 10:
                if palpite in lista_numeros:
                    print(f'\n⚠️  {adivinhador}, você já tentou o número {palpite}! Escolha outro.')
                else:
                    return palpite  # Entrega o número válido e encerra a função!
            else:
                print(f'\n{adivinhador}, o número está fora do intervalo (1 a 10). Digite novamente.')
        except ValueError:
            exibir_linha()
            print(f'{adivinhador}, você digitou uma informação inválida. Digite apenas números!')


def pedir_confirmacao(pensador, palpite):
    while True:
        resposta = input(f'{pensador}, o número que você pensou foi o {palpite}? (S/N): ').strip().lower()
        if resposta in ('s', 'n'):
            return resposta == 's'
        print('Resposta inválida! Digite apenas S ou N.\n')


# --- FLUXO PRINCIPAL DO JOGO ---
limpar_tela()
lista_numeros = []

nome_pensador = input('Qual o seu nome? ').strip().title()
exibir_linha()

print(f'{nome_pensador}, pense em um número de 1 a 10.\n')
input('Aperte Enter após pensar no número...')
exibir_linha()

nome_adivinhador = input('Qual o nome de quem vai tentar adivinhar? ').strip().title()

while True:
    if len(lista_numeros) == 10:
        exibir_linha()
        print(f'🤔 Todos os 10 números já foram tentados! {nome_pensador}, tem certeza que não esqueceu?')
        break

    tentativa = pedir_palpite(nome_adivinhador, nome_pensador, lista_numeros)
    exibir_linha()

    acertou = pedir_confirmacao(nome_pensador, tentativa)
    print()

    if acertou:
        total = len(lista_numeros) + 1
        print(f'🎉 {nome_adivinhador}, você acertou o número de {nome_pensador} em {total} tentativa(s)! Parabéns!')
        break
    else:
        lista_numeros.append(tentativa)

input('\nPressione Enter para sair...')