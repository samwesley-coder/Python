r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('As medidas podem formar um triângulo.')
    if r1 == r2 == r3:
        print('O triângulo formado é um triângulo equilátero, pois tem os lados iguais.')
    elif r1 != r2 != r3 and r3 != r1:
        print('O triângulo formado é um escaleno, pois tem todos os lados diferentes.')
    else:
        print('O triângulo formado é um Isósceles, pois tem dois lados iguais.')
else:
    print('As medidas não podem formar um triângulo!')