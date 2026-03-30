import json

with open("proyect_JSON.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def listar_continentes():
    continentes = set()
    for loc in data["localidades"]:
        continentes.add(loc["info"]["continente"])
    return list(continentes)



