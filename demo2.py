import beaupy

def sub_menu_marcas():
	menu_marcas = ["1 - Listar", "2 - Inserir", "3 - Voltar"]
	while True:
		print("MENU MARCAS:")
		op = beaupy.select(menu_marcas, cursor="->", cursor_style="red", return_index = True) + 1
		match op:
			case 1:
				pass
			case 2:
				pass
			case 3:
				return


def menu():
	menu_principal = ["1 - Marcas", "2 - Modelos", "3 - Pesquisa", "4 - Listagens", "5 - Sair"]
	while True:
		print("MENU:")
		op = beaupy.select(menu_principal, cursor="->", cursor_style="red", return_index = True) + 1
		match op:
			case 1:
				sub_menu_marcas()
			case 2:
				pass
			case 3:
				pass
			case 4:
				pass
			case 5:
				print("XAU XAU")
				return

menu()