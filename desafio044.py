# Meu código abaixo

# produto = float(input('O produto custa: R$'))
# pagamento = str(input('Forma de pagamento: ')).lower()
# if pagamento == 'dinheiro':
#    print(f'Pagando em dinheiro você tem 10% de desconto.')
#    print(f'Agora você vai pagar {produto - (produto * 10/100)}R$.')
# elif pagamento == 'a vista no cartão':
#    print(f'Pagando a vista no cartão você tem 5% de desconto.')
#    print(f'Agora você vai pagar {produto - (produto * 5/100)}R$.')
# elif pagamento == '2x':
#    print(f'O preço é o mesmo.')
# elif pagamento >= '3x':
#    print(f'Você terá 20% de juros e o produto irá custar {produto + (produto * 20/100)}R$.')

# O Gustavo Guanabara utilizou a criação de opções de pagamento com print('Formas de pagamento: opção [1]dinheiro [2]a vista no cartão etc)
# O modelo dele faz mais sentido, pois a chance do programa dar errado é menor.
# Se eu digitar qualquer coisa em pagamento que não seja as opções que existem no if e elifs ele sempre retorna o print do último elif.

# Código do Guanabara que evita os erros do programa com as respostas do usuário

preço = float(input('Preço das compras: R$'))
print("""FORMAS DE PAGAMENTO
[ 1 ] à vista no dinheiro ou cheque
[ 2 ] à vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão""")
opção = int(input('Qual é a opção? '))




