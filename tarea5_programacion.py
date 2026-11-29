INVENTARIO = [
    ["A001", "Teclado mecánico", 12, 20],
    ["A002", "Mouse inalámbrico", 30, 25],
    ["A003", "Monitor 24 pulgadas", 4, 10],
    ["A004", "Cable HDMI", 8, 15],
    ["A005", "Memoria USB 64GB", 50, 40],
    ["A006", "Impresora láser", 2, 5],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def imprimir_informe(matriz):
    print("=" * 62)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Código':<10}{'Nombre del artículo':<30}{'Cantidad a pedir':>18}")
    print("-" * 62)
    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10}{nombre:<30}{cantidad:>18}")
    print("=" * 62)


def main():
    imprimir_informe(INVENTARIO)


if __name__ == "__main__":
    main()
