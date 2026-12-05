#Ler largura e altura de uma parede, calcular sua área e quantos litros de tinta pintam ela inteira.
#Cada litro de tinta pinta 2m quadrados
altura = float(input('Qual a altura da parede?:'))
largura = float(input('Qual a largura da parede?:'))
area = altura * largura
print(f'A aréa da parede é de {area:.2f}m²')
tinta = int(area / 2)
print(f'Para pintar uma parede de {area:.2f}m² é necessário {tinta} baldes de tinta')
