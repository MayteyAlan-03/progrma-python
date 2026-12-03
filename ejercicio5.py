
# PROBLEMA 3: GESTIÓN DE INVENTARIO Y REABASTECIMIENTO

# Matriz de inventario:
# [Código, Nombre, Stock actual, Stock mínimo]

inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 4, 12],
    ["A004", "Audifonos", 6, 10],
    ["A005", "Impresora", 15, 15]
]

# Función para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad

# Mostrar resultados
print("REPORTE DE REABASTECIMIENTO")
print("--------------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(nombre, ":", cantidad, "unidades a solicitar")

print("--------------------------------")
print("Proceso finalizado.")
