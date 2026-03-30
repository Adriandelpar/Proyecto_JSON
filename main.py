from funciones import *

def mostrar_menu():
    print("""\n===== MENÚ =====
    1. Listar continentes
    2. Contar países por continente
    3. Mostrar países y ciudades de un continente
    4. Buscar ciudad
    5. Ciudad más poblada
    0. Salir""")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            continentes = listar_continentes()
            print("\nContinentes:")
            for c in continentes:
                print("- ",c)

        elif opcion == "2":
            conteo = contar_paises_por_continente()
            print("\nPaíses por continente:")
            for cont, num in conteo.items():
                print(cont,": ",num)

        elif opcion == "3":
            paises_y_ciudades();
        elif opcion == "4":
            buscar_ciudad()
        elif opcion == "5":
            poblacion_capitales_por_continente()
        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, prueba otra vez.")
main()