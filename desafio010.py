#Ler quanto de dinheiro tem na carteira e quantos dolares posso comprar. Dolar: 3,27
c = float(input('Quanto de dinheiro na carteira eu tenho?'))
dolar = 3.27
con = c / dolar
print(f'Com {c:.2f} reais eu consigo comprar {con:.2f} de dolar!')
#OBS: não usar o separador decimal com virgula, mas somente pontos ( . )
#OBS: caso seja usado virgula o interpretador irá entender como tupla
#OBS: a variavel con de conversão não pode estar com o valor atribuído entre aspas
#OBS: caso fique entre aspas ela não realiza a divisão e define o valor atribuído como texto