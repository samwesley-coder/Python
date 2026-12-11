from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
if idade <= 9:
    print(f'Você faz parte da categoria MIRIM, pois você tem {idade} anos de idade.')
elif idade > 9 and idade <= 14:
    print(f'Você faz parte da categoria INFANTIL, pois você tem {idade} anos de idade.')
elif idade >= 15 and idade <= 19:
    print(f'Você faz parte da categoria JUNIOR, pois você tem {idade} anos de idade')
elif idade == 25:
    print(f'Você faz parte da categoria SÊNIOR, pois você tem {idade} anos de idade.')
else:
    print(f'Você faz parte da categoria MASTER, pois você tem {idade} anos de idade.')
