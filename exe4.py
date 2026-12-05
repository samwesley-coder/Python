#Programa que leia algo pelo teclado e mostre seu tipo primitivo e todas as informações sobre ele.
nome = input('Digite seu nome:')
print(type(nome))
print(nome.isupper())
print(nome.isalnum())
print(nome.isnumeric())
print(nome.isalpha())
print(nome.isdecimal())
print(nome.isspace())