#Criar um programa que leia o nome de uma cidade e diga se ela começa ou o nome ''Santo''
cidade = str(input('Digite o nome da cidade: '))
if cidade[:5] == 'Santo':
    print('Sua cidade começa com Santo')
else:
    print('Sua cidade não começa com Santo')