import json

with open("proyect_JSON.json", "r", encoding="utf-8") as f:
    data = json.load(f)


def listar_continentes():
    continentes = set()
    for loc in data["localidades"]:
        continentes.add(loc["info"]["continente"])
    return list(continentes)



def contar_paises_por_continente():
    conteo = {}
    for loc in data["localidades"]:
        cont = loc["info"]["continente"]
        conteo[cont] = conteo.get(cont, 0) + 1
    return conteo



def paises_y_ciudades():
    continente = input("Introduce un continente: ")

    for loc in data["localidades"]:
        info = loc["info"]

        if info["continente"].lower() == continente.lower():
            pais = info["pais"]["nombre"]
            ciudades = info["pais"]["capital"]["ciudades_importantes"]

            print("\nPaís: ",pais)
            print("Ciudades importantes:")
            for c in ciudades:
                print(" - ",c['nombre'])




