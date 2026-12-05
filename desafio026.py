# Mosrar uma frase e: quantas letras (a) tem, onde aparece o primeiro a e onde aparece o último a
frase = str(input('A frase é: '))
print(f'Na frase a letra A apareceu {frase.lower().count("a")} vezes')
if frase[0] == 'A':
    print(f'Na frase a letra A maiúscula aparece no índice zero.')
if 'a' in frase[15:].lower():
    print(f'Na frase a última letra a aparece depois do índice 15.')
