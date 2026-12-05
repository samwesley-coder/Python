# Ler o salário de um funcionário e calcular seu aumento.
# Se o salário for maior de 1.250,00 o aumento é de 10%.
# Se o salário for inferior ou igual a 1.250,00, será de 15%.
salário = float(input('Qual o salário do funcionário? '))
if salário > 1250:
    print(f'Seu salário agora é {salário + salário * 10/100}')
if salário <= 1250:
    print(f'Seu salário agora é {salário + salário * 15/100}')    