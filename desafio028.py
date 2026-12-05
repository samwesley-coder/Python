# O computador deve ler um número, o usuário deve adivinhar para saber se venceu ou perdeu
import random
num = random.randint(1, 5)
escolha = int(input('Adivinhe o número que o random escolheu:'))
if escolha != num:
    print('Você errou!')
else: 
    print('Você acertou!')