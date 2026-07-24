import math

print("MENÚ CÁLCULO DE ÁREAS Y PERÍMETROS")
print("1. Círculo")
print("2. Triángulo")
print("3. Cuadrado")
print("4. Rectángulo")
print("5. Rombo")
print("6. Romboide")
print("7. Trapecio")
print("8. Polígono regular")

opcion = int(input("Indique su opción: "))

if opcion == 1:
    radio = float(input("Digite el radio: "))

    if radio <= 0:
        print("El radio debe ser positivo.")
    else:
        area = math.pi * radio ** 2
        perimetro = 2 * math.pi * radio

        print(f"Área del círculo: {area:.2f}")
        print(f"Perímetro del círculo: {perimetro:.2f}")

elif opcion == 2:
    base = float(input("Digite la base: "))
    altura = float(input("Digite la altura: "))
    lado1 = float(input("Digite el lado 1: "))
    lado2 = float(input("Digite el lado 2: "))
    lado3 = float(input("Digite el lado 3: "))

    if (base <= 0 or altura <= 0 or lado1 <= 0 or lado2 <= 0 or lado3 <= 0):
        print("Todas las medidas deben ser positivas.")
        
    else:
        area = (base * altura) / 2
        perimetro = lado1 + lado2 + lado3

        print(f"Área del triángulo: {area:.2f}")
        print(f"Perímetro del triángulo: {perimetro:.2f}")

elif opcion < 1 or opcion > 8:
    print("Opción inválida.")


                   
