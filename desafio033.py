# Ler três números e mostrar na tela qual é o maior e qual é o menor
a = int(input('Primeiro número: '))
b = int(input('Segundo número: '))
c = int(input('Terceiro número: '))
# Qual o menor número
menor = a
if b<a and b<c:
    menor = b
if c<a and c<b:
    menor = c
# Qual o maior número
maior = a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c
print(f'O maior número é o {maior}! E o menor número é o {menor}!')
# Mesmo que eu tenha uma variável com seu valor atribuído eu posso colocar em outra variável criada a partir de condições ou não.
# A variável (a) tem seu valor atribuído através do input, mas posso atribuir a variável (a) e seu valor na variável menor ou maior
# Posso mudar o que é atribuído na variável (menor) e (maior) pelas condicionais. Se a condicional for atendida menor = a e etc... 