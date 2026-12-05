#Ler um número de 0 a 9999 e msotrar na tela cada um dos digitos separados
num = str(input('Digite um número: '))
print(f'A unidade do número é {num[3]}')
print(f'A dezena do número é {num[2]}')
print(f'A centa do número é {num[1]}')
print(f'E o milhar do número é {num[0]}')