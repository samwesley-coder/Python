#Ler o nome da pessoa e mostrar o nome com as letras maiúsculas, minúsculas...
#... quantas letras tem e quantas letras tem o primeiro nome
nome = str(input('Digite seu nome completo:'))
print(nome.upper())
print(nome.lower())
print(len(nome) - nome.count(' '))
# É possível remover espaços com o comando - objeto.count(' ')
print(f'Seu primeiro nome tem {nome.find(" ")} letras')
# Para utilizar a função find dentro de print(f') é necessário que .find() tenha aspas duplas >>("")
# Também é necessário que esteja detro das chaves {}
separar = nome.split()
print(f'Seu primeiro nome é {separar[0]} e ele tem {len(separar[0])} letras ao todo.')
# Posso utilizar a função .split para criar uma lista com os nomes separados...
#... com a própria indexação e utilizar o índice 0 para me referir ao primeiro da lista
# Com o primeiro da lista eu posso colocar a variável e o índice com a função len dentro das chaves
