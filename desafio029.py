# Ler a velocidade de um carro
# Se ele ultrapassar 80km/h mostre um mensagem de multa
# A multa custa 7 reais por Km acima do limite

velocidade = float(input('Digite a velocidade do carro em km/h: '))
multa = float(7.00)
if velocidade > 80:
    print('Você foi multado por exceder o limite de velocidade.')
    print(f'A multa custa {multa}R$ por limite excedido.')
    print(f'O total da sua multa é {multa * (velocidade-80)}R$.')
else:
    print('Mantenha essa velocidade constante!')
print('Tenha cuidado enquanto dirige e tenha um bom dia.')    