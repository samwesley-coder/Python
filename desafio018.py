#Ler um ângulo qualquer e mostrar na tela o valor de seno, cosseno e tangente
import math
ângulo = float(input('Digite o ângulo:'))
seno = math.sin(math.radians(ângulo))
cosseno = math.cos(math.radians(ângulo))
tangente = math.tan(math.radians(ângulo))
print(f'O seno do ângulo é {seno:.2f}, o cosseno é {cosseno:.2f} e a tangente é {tangente:.2f}')