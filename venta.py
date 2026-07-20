def calcular_total(subtotal, descuento, iva):
    subtotal_descuento = subtotal - (subtotal * descuento / 100)
    total = subtotal_descuento + (subtotal_descuento * iva / 100)
    return total
