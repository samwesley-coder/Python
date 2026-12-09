from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
print(f'Quem nasceu em {nasc} tem {idade} em {atual}.')
if idade == 18:
    print('Você deve se alistar imediatamente.')
elif idade < 18:
    saldo = 18 - idade
    print(f'Você ainda não tem 18 anos. Faltam ainda {saldo} anos para o alistamento.')
elif idade > 18:
    saldo = idade - 18
    print(f'Você está atrasado! Você passou {saldo} anos do alistamento obrigatório no exército.')
