"""Menu de un restaurante con promocion por categoria y precio."""

CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 25000
DESCUENTO = 0.15

menu = [
    ["Hamburguesa clásica", "Platos fuertes", 22000],
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Sopa de mondongo", "Sopas", 18000],
    ["Limonada de coco", "Bebidas", 9000],
    ["Jugo natural", "Bebidas", 6000],
    ["Brownie con helado", "Postres", 12000],
    ["Tres leches", "Postres", 8500],
]


def calcular_precio_final(categoria: str, precio_base: float) -> float:
    """Aplica el descuento solo a la categoria objetivo sobre el umbral."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return round(precio_base * (1 - DESCUENTO), 2)
    return precio_base


def mostrar_menu(matriz: list[list]) -> None:
    """Muestra el menu con los precios base y finales."""
    print("=" * 62)
    print(f"{'PRODUCTO':<24}{'PRECIO BASE':>16}{'PRECIO FINAL':>20}")
    print("=" * 62)

    for nombre, categoria, precio_base in matriz:
        precio_final = calcular_precio_final(categoria, precio_base)

        nota = f" ({DESCUENTO:.0%} desc.)" if precio_final < precio_base else ""
        print(
            f"{nombre:<24}${precio_base:>14,.0f}   "
            f"${precio_final:>14,.0f}{nota}"
        )

    print("=" * 62)


def main() -> None:
    print(
        f"Promoción: {DESCUENTO:.0%} en '{CATEGORIA_OBJETIVO}' "
        f"con precio base mayor a ${UMBRAL:,}\n"
    )
    mostrar_menu(menu)


if __name__ == "__main__":
    main()
