#Ler um salário de um funcionário e mostrar seu salário com 15% de aumento
salario = float(input('O Funcionário ganha:'))
aumento = salario + (salario * 15/100)
print(f'O Funcionário ganhou um aumento!')
print(f'Agora seu salário é de {aumento}R$!')