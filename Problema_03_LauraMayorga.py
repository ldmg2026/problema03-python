# Nombre del estudiante: [LAURA DANIELA MAYORGA GUTIÉRREZ]
# Grupo: [213022_1099]
# Programa: [Ingeniería de Multimedia]
# Código Fuente: autoría propia
# Problema 3 - Matriz de inventario y reabastecimiento

def registrar_inventario():
    inventario = []

    cantidad_articulos = int(input("Ingrese la cantidad de articulos a registrar: "))

    for i in range(cantidad_articulos):
        print(f"\nRegistro del articulo {i + 1}")

        codigo = input("Ingrese el codigo del articulo: ")
        nombre = input("Ingrese el nombre del articulo: ")
        stock_actual = int(input("Ingrese el stock actual: "))
        stock_minimo = int(input("Ingrese el stock minimo requerido: "))

        articulo = [codigo, nombre, stock_actual, stock_minimo]
        inventario.append(articulo)

    return inventario


def identificar_reabastecimiento(inventario):
    articulos_reabastecer = []

    for articulo in inventario:
        if articulo[2] < articulo[3]:
            articulos_reabastecer.append(articulo)

    return articulos_reabastecer


def mostrar_resultados(articulos_reabastecer):
    print("\n--- REPORTE DE REABASTECIMIENTO ---")

    if len(articulos_reabastecer) > 0:
        print("Los siguientes articulos necesitan reabastecimiento:\n")

        for articulo in articulos_reabastecer:
            print(f"Codigo: {articulo[0]}")
            print(f"Nombre: {articulo[1]}")
            print(f"Stock actual: {articulo[2]}")
            print(f"Stock minimo requerido: {articulo[3]}")
            print(f"Unidades faltantes: {articulo[3] - articulo[2]}")
            print("-----------------------------")
    else:
        print("No hay articulos que necesiten reabastecimiento.")


def main():
    inventario = registrar_inventario()
    articulos_reabastecer = identificar_reabastecimiento(inventario)
    mostrar_resultados(articulos_reabastecer)


main()