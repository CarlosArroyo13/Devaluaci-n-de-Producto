# Nombre de archivo: W4P1 Arroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 12/11/2025
# Descripción: Escribir un programa que realice el método de amortización
# para determinar la devaluación de un bien.


# Se solicitan datos al usuario y se manejan excepciones para evitar datos erroneos
while True:
    nombreDeBien = input("Introduce el nombre del bien o elemento: ")
    if nombreDeBien.replace(" ","").isalpha():
        break
    print("El dato a introducir debe ser una cadena de texto")

while True:
    try:
        yearCompra = int(input("Introduce el año de compra: "))
        if yearCompra:
            break
    except ValueError:
        print("El dato a introducir debe ser un valor númerico")

while True:
    try:
        costo = int(input("Introduce el costo ($): "))
        if costo:
            break
    except ValueError:
        print("El dato a introducir debe ser sin el signo de $")

while True:
    try:
        valorRecuperacion = int(input("Introduce el valor de recuperación del articulo ($): "))
        if valorRecuperacion:
            break
    except ValueError:
        print("El dato a introducir debe ser sin el signo de $")

while True:
    try:
        duracionEstimada = int(input("Introduce la duración estimada (en años): "))
        if duracionEstimada:
            break
    except ValueError:
        print("El dato a introducir debe ser un valor númerico")


# Se imprimen datos ingresados por el usuario para su visualización
print(f"\nDescripción: {nombreDeBien}")
print(f"Año de compra: {yearCompra}")
print(f"Costo: ${costo}")
print(f"Duración estimada: {duracionEstimada} años")
print("Método de devaluación: Linea recta" + "\n")

# Se imprime encabezado de tabla
print("\t\t\t\t" + f"TABLA DE DEVALUACIÓN DE {nombreDeBien.upper()}")
print("=" * 100 + "\n")

# Se inicializan variables para el recorrido de la iteración desde el valor inicial
montoDevaluacion = (costo - valorRecuperacion) / duracionEstimada
valorInicial = costo
devaluacionTotal = montoDevaluacion
valorFinal = costo - montoDevaluacion

# Se imprimen encabezados de tabla con sus dimensiones de f-strings para alinear con valores de la iteración
print(f"{'AÑO':<8}{'VALOR INICIAL':>20}{'MONTO DE DEVALUACIÓN':>25}{'DEVALUACIÓN TOTAL':>25}{'VALOR FINAL':>20}")

for i in range(yearCompra, yearCompra + duracionEstimada):
    # Se iteran valores y se aplican f-strings para alinear en tabla 
    print(f"{i:<8} {valorInicial:>18,.2f} {montoDevaluacion:>18,.2f} {devaluacionTotal:>25,.2f} {valorFinal:>25,.2f}")
    # Se realiza reasiganción de variables con los nuevos valores de la iteración recorrida 
    valorInicial = valorInicial - montoDevaluacion
    devaluacionTotal = devaluacionTotal + montoDevaluacion
    valorFinal = valorFinal - montoDevaluacion
