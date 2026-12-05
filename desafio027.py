#Pedir o nome completo de uma pessoa, mostrar o primeiro e último nome
nome = str(input('Digite seu nome completo: ')).split()
print(f'Seu primeiro nome é {nome[0]}')
print(f'Seu útimo nome é {nome[1]}')
