# Aqui é necessário fazer uma importação do módulo padrão datetime com a função date para termos acesso da atual
# Da função date eu posso utilizar o atributo year. Para estudar ele é só ir em: https://docs.python.org/3/library/datetime.html#module-datetime
# Aqui é necessário conhecimentos de condicionais e condicionais aninhadas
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
