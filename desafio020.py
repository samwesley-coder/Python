#Fazer um programa que leia (input) o nome dos quatro alunos...
#... e mostre a ordem sorteada de apresentação dos trabalhos escolares
import random
n1 = input('Primeiro aluno:')
n2 = input('Segundo aluno:')
n3 = input('Terceiro aluno:')
n4 = input('Quarto aluno:')
lista = [n1, n2, n3, n4]
random.shuffle(lista)
print(f'A ordem dos alunos para apresentar o trabalho é {lista}')
#Não é necessário criar variável para usar a função shuffle
#Pode ser escrito tanto list ou lista
#Shuffle não pode ser usado como variável para ser mostrado no print(f'{}). Ele somente embaralha o que está na lista e monta uma nova.
