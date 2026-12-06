"""Fase 5 de Fundamentos de Programación: reabastecimiento de inventario."""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades que faltan para alcanzar el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene el código, el nombre, el stock actual y el mínimo.
    inventario = [
        ["A001", "Cuadernos", 5, 12],
        ["A002", "Lápices", 15, 15],
        ["A003", "Borradores", 11, 8],
        ["A004", "Marcadores", 0, 6],
        ["A005", "Carpetas", 9, 10],
    ]

    print("REABASTECIMIENTO DE INVENTARIO")
    print(f"{'Artículo':<18} {'Cantidad a pedir':>16}")
    print("-" * 35)

    for codigo, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<18} {cantidad:>16}")


if __name__ == "__main__":
    main()
