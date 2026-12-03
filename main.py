
from functions import *

paquetes = {
    'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
    'TW002': ['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
    'TW004': ['Altiplano Trek', 'aventura', 8, False, True, 'Arica'],
    'TW005': ['Playa Relax', 'relax', 5, True, False, 'La Serena'],
    'TW006': ['Santiago Histórico', 'cultural', 3, False, True, 'Santiago']
}

oferta = {
    "TW001": [85000, 20],
    "TW002": [62000, 12],
    "TW003": [299000, 0],
    "TW004": [10000, 8],
    "TW005": [18000, 15],
    "TW006": [25000, 25]
}

opcion = 0

while opcion != 6:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de paquete")
    print("2. Búsqueda de paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("====================================")

    opcion = leer_opcion()

    if opcion == 1:

        tipo = input("Ingrese tipo de paquete a consultar: ")
        cupos_tipo(tipo, paquetes, oferta)

    elif opcion == 2:

        valido = False

        while not valido:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    valido = True
                else:
                    print("Ingrese precios válidos")

            except:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, paquetes, oferta)

    elif opcion == 3:

        continuar = "s"

        while continuar == "s":

            codigo = input("Ingrese código del paquete:\n ")

            try:
                nuevo_precio = int(input("Ingrese nuevo precio:\n "))

                if nuevo_precio > 0:
                    resultado = actualizar_precio(
                        codigo, nuevo_precio, oferta
                    )

                    if resultado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser mayor que cero")

            except:
                print("Debe ingresar un precio entero")

            continuar = input(
                "¿Desea actualizar otro precio (s/n)?:\n").lower()

    elif opcion == 4:

        codigo = input("Ingrese código del paquete:\n ").strip()
        nombre = input("Ingrese nombre del paquete:\n ")
        tipo = input("Ingrese tipo (aventura/relax/cultural):\n ").lower()

        try:
            duracion = int(input("Ingrese duración (días):\n "))
        except:
            duracion = 0

        vuelo = input("¿Incluye vuelo? (s/n):\n ").lower()
        guia = input("¿Incluye guía turístico? (s/n):\n ").lower()
        ciudad = input("Ingrese ciudad base:\n ")

        try:
            precio = int(input("Ingrese precio:\n "))
        except:
            precio = 0

        try:
            cupos = int(input("Ingrese cupos:\n "))
        except:
            cupos = -1

        if not validar_codigo(codigo):
            print("El código no puede estar vacío")

        elif buscar_codigo(codigo, oferta):
            print("El código ya existe")

        elif not validar_nombre(nombre):
            print("El nombre no puede estar vacío")

        elif not validar_tipo(tipo):
            print("Tipo de paquete inválido")

        elif not validar_duracion(duracion):
            print("La duración debe ser mayor que cero")

        elif not validar_vuelo(vuelo):
            print("Debe ingresar s o n para el vuelo")

        elif not validar_guia(guia):
            print("Debe ingresar s o n para el guía")

        elif not validar_ciudad(ciudad):
            print("La ciudad no puede estar vacía")

        elif not validar_precio(precio):
            print("El precio debe ser mayor que cero")

        elif not validar_cupos(cupos):
            print("Los cupos no pueden ser negativos")

        else:

            if vuelo == "s":
                incluye_vuelo = True
            else:
                incluye_vuelo = False

            if guia == "s":
                incluye_guia = True
            else:
                incluye_guia = False

            resultado = agregar_paquete(
                codigo, nombre, tipo, duracion,
                incluye_vuelo, incluye_guia, ciudad,
                precio, cupos, paquetes, oferta
            )

            if resultado:
                print("Paquete agregado")
            else:
                print("El código ya existe")

    elif opcion == 5:

        codigo = input("Ingrese código del paquete:\n ")

        resultado = eliminar_paquete(codigo, paquetes, oferta)

        if resultado:
            print("Paquete eliminado")
        else:
            print("El código no existe")


print("Programa finalizado.")
