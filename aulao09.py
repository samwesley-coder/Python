#Aula sobre manipulação de strings
frase = 'Curso', 'em', 'Vídeo', 'Python'
print(' '.join(frase))

# A função len() conta quantos caracteres tem no total da str
# O método .upper() deixa todas as letras em maiúsculas
# O método .lower() deixa todas as letras em minúsculas
# O método .capitalize() deixa somente a primeira letra em maiúscula e o resto minúscula
# O método .title() deixa as letras maiúsculas depois de cada espaço
# O método .strip() remove espaços em excesso no início e final das str
# O método .rstrip() remove somente os espaços in the right side of str
# O método .ltrip() remove somente os espaços in the left side of str
# O método .split() separa a frase em várias str e cada uma com seu índice partiular...
#... e retorna as str separadas em uma lista uma após a outra
# O método -.join(frase) serve para juntar str separadas com sua própria indexação...
#... em uma só str com indexação do início ao final do texto. Podemos fazer com '-' e ' '.