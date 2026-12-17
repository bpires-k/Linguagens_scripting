import beaupy, time, os
from funcoes_json import save, load


filename = "json/livros.json"

livros = load(filename)

menu_principal = ["1 - Adicionar", "2 - Consultar", "3 - Pesquisar livros", "4 - Sair"]
menu_pesquisa = ["Título", "Autor", "Ano", "Preço", "Categoria", "Cancelar"]

def print_livros(lista_livros):
	for livro in lista_livros:
		for key, value in livro.items():
			print(f"{key} : {value}")
		print("")
	print(45*"=")

def pesquisar_livros(i):
	pl = []
	for livro in livros:
		for key, value in livro.items():
			if i == value:
				pl.append(livro)
	return pl
				
def adicionar_livro():
	print("Indique os dados do livro a adicionar")
	titulo = beaupy.prompt("Título: ")
	autor = beaupy.prompt("Autor: ")
	ano = beaupy.prompt("Ano: ")
	preco = beaupy.prompt("Preço: ")
	categoria =beaupy.prompt("Categoria: ")
	livros.append({
		"titulo": titulo,
		"autor": autor,
		"ano": int(ano),
		"preco": float(preco),
		"categoria": categoria
	})
	save(livros, filename)
	print("Livro adicionado")
	return

def consultar_livro():
	print_livros(livros)
	return

def menu_pesquisar_livro():
	op = beaupy.select(menu_pesquisa, cursor="->", cursor_style="red", return_index = True) + 1
	match op:
		case 1:
			livros_pesquisados = pesquisar_livros(beaupy.prompt("Qual é o título do livro? "))
			print_livros(livros_pesquisados)
			return
		case 2:
			livros_pesquisados = pesquisar_livros(beaupy.prompt("Qual é o autor? "))
			print_livros(livros_pesquisados)
			return
		case 3:
			livros_pesquisados = pesquisar_livros(int(beaupy.prompt("Qual é o ano? ")))
			print_livros(livros_pesquisados)
			return
		case 4:
			livros_pesquisados = pesquisar_livros(float(beaupy.prompt("Qual é o preço? ")))
			print_livros(livros_pesquisados)
			return
		case 5:
			livros_pesquisados = pesquisar_livros(beaupy.prompt("Qual é a categoria? "))
			print_livros(livros_pesquisados)
			return
		case 6:
			return


def menu():
	while True:
		op = beaupy.select(menu_principal, cursor="->", cursor_style="red", return_index = True) + 1
		match op:
			case 1:
				adicionar_livro()
			case 2:
				consultar_livro()
			case 3:
				menu_pesquisar_livro()
			case 4:
				print("Até à próxima")
				return

menu()
