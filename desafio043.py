peso = float(input('Qual seu peso? '))
altura = float(input('Qual sua altura? '))
imc = peso / (altura * altura)
print(f'Seu índice de Massa corporal é de {imc:.2f}.')
if imc < 18.5:
    print('Você está abaixo do peso.')
    print('Coma mais carboidrato e faça uma dieta hipercalórica.')
elif imc >= 18.5 and imc <= 25.0:
    print('Você tem o peso ideal.')
    print('Mantenha-se em forma!')
elif imc >= 25.0 and imc <= 30.0:
    print('Você está com sobrepeso!')
    print('Faça uma dieta rica em proteína, mas com menos carboidrato e gorduras.')
elif imc >= 30.0 and imc <= 40.0:
    print('Você está obeso.')
    print('Faça uma dieta com menos carboidratos e faça exercícios.')
else:
    print('Você vai morrer antes do natal de obesidade mórbida.')

