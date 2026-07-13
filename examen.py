

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    return input("Ingrese opción: ")

def stock_plataforma(plataforma, juegos, inventario):
    total = 0

    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]
    print(f"El total de stock disponibles es: {total}")

def busqueda_precio(p_min, p_max, juegos, inventario):
    lista = []
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            lista.append(f"{titulo}--{codigo}")
    lista.sort()
    if len(lista) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        print("Los juegos encontrados son:", lista)

def buscar_codigo(codigo, juegos):
    codigo = codigo.upper()

    for cod in juegos:
        if cod.upper() == codigo:
            return cod
    return None

def actualizar_precio(codigo, nuevo_precio, juegos, inventario):
    codigo_real = buscar_codigo(codigo, juegos)

    if codigo_real is None:
        return False
    
    inventario[codigo_real][0] = nuevo_precio
    return True

def validar_codigo(codigo):
    return codigo.strip() != ""

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_plataforma(plataforma):
    return plataforma.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ["E", "T", "M"]

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ["s", "n"]


def validar_editor(editor):
    return editor.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock >= 0

def agregar_juego(codigo, titulo, plataforma, genero,
                  clasificacion, multiplayer,
                  editor, precio, stock,
                  juegos, inventario):

    if buscar_codigo(codigo, juegos) is not None:
        return False
    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion.upper(),
        multiplayer,
        editor
    ]
    inventario[codigo] = [precio, stock]
    return True
def eliminar_juego(codigo, juegos, inventario):
    codigo_real = buscar_codigo(codigo, juegos)
    if codigo_real is None:
        return False
    del juegos[codigo_real]
    del inventario[codigo_real]
    return True
def main():
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
    }
    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2]
    }
    while True:

        mostrar_menu()
        opcion = leer_opcion()

        if opcion == "1":
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma, juegos, inventario)

        elif opcion == "2":
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max > p_min:
                        break
                    else:
                        print("Debe ingresar un rango válido.")
                except:
                    print("Debe ingresar valores enteros")

            busqueda_precio(p_min, p_max, juegos, inventario)
        elif opcion == "3":
            while True:
                codigo = input("Ingrese código del juego: ")
                while True:
                    try:
                        nuevo = int(input("Ingrese nuevo precio: "))
                        if nuevo > 0:
                            break
                        else:
                            print("Precio inválido.")
                    except:
                        print("Debe ingresar valores enteros")
                if actualizar_precio(codigo, nuevo, juegos, inventario):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if seguir == "n":
                    break
        elif opcion == "4":
            codigo = input("Ingrese código del juego: ").upper()
            titulo = input("Ingrese título: ")
            plataforma = input("Ingrese plataforma: ")
            genero = input("Ingrese género: ")
            clasificacion = input("Ingrese clasificación: ").upper()
            multiplayer = input("¿Es multiplayer? (s/n): ").lower()
            editor = input("Ingrese editor: ")
            try:
                precio = int(input("Ingrese precio: "))
                stock = int(input("Ingrese stock: "))
            except:
                print("Precio o stock inválido.")
                continue
            if not validar_codigo(codigo):
                print("Código inválido")
                continue
            if not validar_titulo(titulo):
                print("Título inválido")
                continue
            if not validar_plataforma(plataforma):
                print("Plataforma inválida")
                continue
            if not validar_genero(genero):
                print("Género inválido")
                continue
            if not validar_clasificacion(clasificacion):
                print("Clasificación inválida")
                continue
            if not validar_multiplayer(multiplayer):
                print("Multiplayer inválido")
                continue
            if not validar_editor(editor):
                print("Editor inválido")
                continue
            if not validar_precio(precio):
                print("Precio inválido")
                continue
            if not validar_stock(stock):
                print("Stock inválido")
                continue
            multi = multiplayer == "s"
            if agregar_juego(
                    codigo,
                    titulo,
                    plataforma,
                    genero,
                    clasificacion,
                    multi,
                    editor,
                    precio,
                    stock,
                    juegos,
                    inventario):
                print("Juego agregado")
            else:
                print("El código ya existe")
        elif opcion == "5":
            codigo = input("Ingrese código del juego: ")
            if eliminar_juego(codigo, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")
        elif opcion == "6":
            print("Programa finalizado.")
            break
        else:
            print("Debe seleccionar una opción válida")
main()