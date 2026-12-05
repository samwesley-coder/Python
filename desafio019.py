#Ler o nome de 4 alunos e sortear um deles para apagar o quadro
#import random
#alunos = ['Samuel',
#'Milena',
#'Tawara',
#'Guilherme']
#sorteio = random.choice(alunos)
#print(f'O aluno sorteado para limpar o quadro foi {sorteio}')

#Correção abaixo

import random
n1 = input('prmeiro aluno:')
n2 = input('Segundo aluno:')
n3 = input('Terceiro aluno:')
n4 = input('Quarto aluno:')
lista = [n1, n2, n3, n4]
sorteio = random.choice(lista)
print(f'O aluno que vai limpar o quadro é {sorteio}')