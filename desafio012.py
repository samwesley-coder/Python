#Ler o preço de um produto e mostre o novo preço com 5% de desconto
preço = float(input('O preço do produto é de:'))
desconto = preço - (preço * 5/100)
print(f'O produto com desconto ficou no valor final de {desconto}R$')
print(f'Se você desconfia que tal produto ta caro... Você não compra!')
# É necessário calcular a porcentagem do produto primeiro antes de realizar o desconto
# O simbolo de porcentagem ( % ) representa o resto da divisão
# Para calcular porcentagem é necessário saber quantos por cento se quer no cálculo e dividir por 100
