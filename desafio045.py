from random import choice
print('==== VAMOS JOGAR PEDRA, PAPEL E TESOURA ====')
op1 = 'pedra'
op2 = 'tesoura'
op3 = 'papel'
escolha = [op1, op2, op3]
eu = input('Eu escolho: ').lower()
pc = choice(escolha)
print(f'Eu, computador escolho: {pc}!')
if eu == 'pedra' and pc == 'pedra':
    print('A rodada deu empate')
elif eu == 'pedra' and pc == 'papel':
    print('O computador ganhou a rodada.')
elif eu == 'pedra' and pc == 'tesoura':
    print('Eu ganhei a rodada.')
elif eu == 'tesoura' and pc == 'pedra':
    print('O computador ganhou a rodada.')
elif eu == 'tesoura' and pc == 'papel':
    print('Eu ganhei a rodada.')
elif eu == 'tesoura' and pc == 'tesoura':
    print('A rodada deu empate')
elif eu == 'papel' and pc == 'papel':
    print('A rodada deu empate.')
elif eu == 'papel' and pc == 'tesoura':
    print('O computador ganhou a rodada.')
elif eu == 'papel' and pc == 'pedra':
    print('Eu ganhei a rodada.')
print('=-=-=-=-=-=- FIM DE JOGO -=-=-=-=-=-=')