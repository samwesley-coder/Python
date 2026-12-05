#Ler um nome de uma pessoa e dizer se tem Silva no nome
requisito = 'Silva'
nome = str(input('Digite um nome completo: '))
if requisito.lower() in nome.lower().split():
    print('Este nome tem Silva')
else:
    print('Este nome não tem Silva')