import os
os.system("cls")
def pedir_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Error: Debe ingresar números enteros")

try:
    a = pedir_entero("Ingrese el primer número entero: ")
    b = pedir_entero("Ingrese el segundo número entero: ")

    resultado = a / b
    print(f"Resultado de {a} / {b} = {resultado}")

except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")
    