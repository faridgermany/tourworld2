def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")

        except:
            print("Debe seleccionar una opción válida")


def cupos_tipo(tipo, paquetes, oferta):
    total = 0

    for codigo in paquetes:
        if paquetes[codigo][1].lower() == tipo.lower():
            total += oferta[codigo][1]

    print("El total de cupos disponibles es:", total)


def busqueda_precio(p_min, p_max, paquetes, oferta):
    encontrados = []

    for codigo in oferta:
        precio = oferta[codigo][0]
        cupos = oferta[codigo][1]

        if precio >= p_min and precio <= p_max and cupos != 0:
            nombre = paquetes[codigo][0]
            encontrados.append(nombre + "--" + codigo)

    encontrados.sort()

    if len(encontrados) > 0:
        print("Los paquetes encontrados son:", encontrados)
    else:
        print("No hay paquetes en ese rango de precios.")


def buscar_codigo(codigo, oferta):
    for clave in oferta:
        if clave.upper() == codigo.upper():
            return True

    return False


def actualizar_precio(codigo, nuevo_precio, oferta):
    if buscar_codigo(codigo, oferta):
        for clave in oferta:
            if clave.upper() == codigo.upper():
                oferta[clave][0] = nuevo_precio
                return True

    return False


def eliminar_paquete(codigo, paquetes, oferta):
    if buscar_codigo(codigo, oferta):
        for clave in list(paquetes.keys()):
            if clave.upper() == codigo.upper():
                del paquetes[clave]
                del oferta[clave]
                return True

    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo in ["aventura", "relax", "cultural"]


def validar_duracion(duracion):
    return type(duracion) == int and duracion > 0


def validar_vuelo(vuelo):
    return vuelo.lower() in ["s", "n"]


def validar_guia(guia):
    return guia.lower() in ["s", "n"]


def validar_ciudad(ciudad):
    return ciudad.strip() != ""


def validar_precio(precio):
    return type(precio) == int and precio > 0


def validar_cupos(cupos):
    return type(cupos) == int and cupos >= 0


def agregar_paquete(codigo, nombre, tipo, duracion_dias,
                    incluye_vuelo, incluye_guia, ciudad_base,
                    precio, cupos, paquetes, oferta):

    if buscar_codigo(codigo, oferta):
        return False

    paquetes[codigo] = [
        nombre, tipo, duracion_dias,
        incluye_vuelo, incluye_guia, ciudad_base
    ]

    oferta[codigo] = [precio, cupos]

    return True
