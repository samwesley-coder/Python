casa = float(input('Quanto custa a casa? '))
salario = float(input('Quanto você ganha? '))
anos = int(input('Quantos anos para pagamento? '))
prestação = (casa / anos) / 12 
print(f'{prestação:.2f}')
if prestação > salario * 30/100:
    print('Empréstimo negado.')
elif prestação <= salario * 30/100:
    print('Empréstimo aprovado.')

# Prática do primeiro exercício do mundo 2 com a minha lógica