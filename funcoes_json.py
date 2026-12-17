import json
 
def save(lista, filename):
    try:
        with open(filename, "w") as f:
            json.dump(lista, f, indent = 4)
    except:
        print(f"ERRO: não foi possível guardar os dados!")

def load(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except:
        return []

FILENAME = "json/carros.json"
 
listaCarros = load(FILENAME)
# save(listaCarros, FILENAME)