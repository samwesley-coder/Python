# Estruturas condicionais aninhadas
# idade = int(input('Digite sua idade: '))
# if idade >= 18:
#     print('Pode tirar a carteira de motorista!')
#     dinheiro = input('Você tem o dinheiro para pagar?').lower()
# if dinheiro == 'não':
#         print('Para tirar a carteira de motorista precisa pagar!')
#     if dinheiro == 'sim':
#         print('Preencha os dados para realizar sua matrícula')
# else:
# print('Ainda não pode tirar a carteira de motorista
campeao = str(input('Qual seu pick na junlge? ')).lower()
if campeao == 'vi':
    print('Bana Morgana.')
elif campeao == 'lee sin' or campeao == 'xin':
    print('Melhor stompar o early game')
elif campeao in 'kindred yi graves':
    print('Foque no farm para ficar forte')
print('Bom jogo')

# Condicionais aninhadas em resumo são condições dentro de outras que criam outras respostas dependendo do que você põe na variável
