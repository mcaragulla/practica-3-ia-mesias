def calcular_total(subtotal, descuento, iva):
    # Validamos que los valores sean números
    if not all(isinstance(valor, (int, float))
               for valor in [subtotal, descuento, iva]):
        raise TypeError("Los valores deben ser números")

    # El subtotal no puede ser negativo
    if subtotal < 0:
        raise ValueError("El subtotal no puede ser negativo")

    # El descuento debe estar entre 0 y 100
    if descuento < 0 or descuento > 100:
        raise ValueError("El descuento debe estar entre 0 y 100")

    # El IVA no puede ser negativo
    if iva < 0:
        raise ValueError("El IVA no puede ser negativo")

    subtotal_descuento = subtotal - (subtotal * descuento / 100)
    total = subtotal_descuento + (subtotal_descuento * iva / 100)

    # Redondeamos el resultado a dos decimales
    return round(total, 2)
