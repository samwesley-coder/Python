n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))
calculo = n1 + n2
media = (calculo / 2)
if media < 5.0:
    print('Você está reprovado.')
elif media >= 5.0 and media < 7.0:
    print('Você está de recuperação.')
else:
    print('Você está aprovado.') 
