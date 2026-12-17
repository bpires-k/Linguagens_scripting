lista_notas = [12, 16, 8, 4, 15, 13, 9, 2, 17, 20, 14, 5]
notas_positivas = [ nota for nota in lista_notas if nota >= 10]
print(sorted(notas_positivas))
