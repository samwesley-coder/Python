# Solicitar um número para o usuário e ver se é par ou impar 
num = int(input('Digite um número: '))
if num % 2 == 0:
    print('O número é par')
else:
    print('O número é impar')
#O símnbolo % serve para vermos o resto da divisão. Se sobrar algo da divisão por 2 que é um número par então o número que está sendo o dividendo é impar.