# Ler um ano qualquer e mostre se ele é bissexto
ano = int(input('Digite um ano: '))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('O ano é bissexto.')
else:
    print('O ano não é bissexto.')
# Para calcular o ano bissexto é necessário estar dentro de 3 critérios
# 1-) Tem que ter o resto da divisão por 4 igual a 0
# 2-) Tem que ter o resto da divisão por 100 diferente de 0
# 3-) Tem que ter o resto da divisão por 400 igual a 0
# Para isso usamos and e or (e, ou)
