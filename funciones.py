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


def buscar_ciudad():
    ciudad_buscar = input("Introduce una ciudad importante: ")

    for loc in data["localidades"]:
        info = loc["info"]
        pais = info["pais"]["nombre"]
        continente = info["continente"]

        ciudades = info["pais"]["capital"]["ciudades_importantes"]

        for c in ciudades:
            if c["nombre"].lower() == ciudad_buscar.lower():
                print("La ciudad ",c['nombre']," está en ",pais," (",continente,")")
                return

    print("Ciudad no encontrada")


def poblacion_capitales_por_continente():
    conteo = {}

    for loc in data["localidades"]:
        info = loc["info"]
        continente = info["continente"]
        poblacion = info["pais"]["capital"]["poblacion"]

        conteo[continente] = conteo.get(continente, 0) + poblacion

    ordenado = sorted(conteo.items(), key=lambda x: x[1], reverse=True)

    print("\nPoblación total de capitales por continente:")
    for cont, total in ordenado:
        print(cont,": ,",total)