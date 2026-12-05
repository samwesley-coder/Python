# Perguntar a distância de uma viagem em km
# Calcular o preço da passagem (R$0,50 * km para viagens até 200km)
# Preço 0.45 para viagens mais longas
distância = float(input('Qual a distância da viagem em km?'))
passagem = float(0.50)
if distância <= 200:
    print(f'O valor da passagem é de {passagem * distância}R$.')
if distância > 200:
    print(f'Você entrou na promoção! A passagem é de {(passagem-0.05) * distância}R$!')
print('Tenha uma viagem azul.')