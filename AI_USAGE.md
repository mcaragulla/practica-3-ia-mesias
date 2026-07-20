# Uso de Inteligencia Artificial en este Proyecto

## Datos del estudiante

- Nombre: Mesias Caragulla
- Carrera: Desarrollo de Software
- Asignatura: Cultura Digital y Ética Profesional
- Práctica: Uso crítico de IA generativa y documentación

## Herramienta utilizada

Para realizar esta práctica utilicé ChatGPT como herramienta de apoyo. La inteligencia artificial me ayudó a generar una primera versión de una función en Python para calcular el total de una venta.

## Prompt utilizado

"Genera una función sencilla en Python que reciba el subtotal de una venta, el porcentaje de descuento y el porcentaje de IVA. La función debe calcular y devolver el total que debe pagar el cliente."

## Código generado inicialmente

La primera versión calculaba correctamente una venta normal, pero no comprobaba si los datos ingresados eran válidos.

## Problemas encontrados

Después de revisar el código línea por línea, encontré los siguientes problemas:

- Permitía ingresar un subtotal negativo.
- Permitía descuentos menores que 0 o mayores que 100.
- No comprobaba si los valores eran números.
- No redondeaba el resultado a dos decimales.
- No tenía mensajes para explicar los errores.

## Cambios realizados

Realicé las siguientes mejoras de manera manual:

- Agregué una validación para comprobar que los valores sean números.
- Evité que el subtotal sea negativo.
- Limité el descuento entre 0 y 100.
- Evité que el IVA sea negativo.
- Agregué mensajes de error.
- Redondeé el resultado final a dos decimales.
- Creé cuatro pruebas para comprobar el funcionamiento de la función.

## Justificación de los cambios

Realicé estos cambios porque una función puede funcionar con datos normales, pero también debe estar preparada para recibir valores incorrectos. Las validaciones ayudan a evitar resultados equivocados y permiten que el programa sea más seguro y fácil de entender.

Las pruebas sirven para comprobar que la función funciona correctamente tanto con valores válidos como con valores incorrectos.

## Reflexión personal

Esta práctica me permitió comprender que utilizar inteligencia artificial no significa copiar directamente todo lo que genera. Primero se debe revisar el código, entender cada línea, probarlo y corregir los posibles errores.

ChatGPT fue una ayuda para comenzar, pero las validaciones, las pruebas y la revisión fueron necesarias para obtener un código más completo. También aprendí que es importante indicar cuándo se utilizó inteligencia artificial dentro de un proyecto.

## Política de uso

Todo código generado o sugerido por inteligencia artificial debe ser revisado, comprendido, probado y documentado antes de utilizarse.
