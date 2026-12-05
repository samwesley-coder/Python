#Ler o comprimento do cateto oposto e do cateto adjacente...
#... de um triângulo retângulo, calcule e mostre o comprimento...
#... da hipotenusa
import math
co = float(input('O cateto oposto vale: '))
ca = float(input('O cateto adjacente vale: '))
hip = math.sqrt(co ** 2 + ca ** 2)
print(f'O comprimento da hipotenusa é de {hip:.2f}cm')
#Exsite na documentação de math as funções: hypot e sqrt
#A função sqrt calcula a raiz quadrada de números. No caso do exercício...
#... ficaria da seguinte forma: hip = math.sqrt(co ** 2 + ca ** 2)
#Com a função hypot fica: hip = math.hypot(co, ca)
