frase = "In 1984 there were 13 instances of a protest with over 1000 people attending"
lista_nr = [int(i) for i in frase.split() if i.isdigit()]
print(lista_nr)
lista_4len = [i for i in frase.split() if len(i) < 4]
print(lista_4len)
