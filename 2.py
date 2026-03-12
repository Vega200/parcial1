import os 
os.system("cls")

def calcular_descuento(precio, descuento=10):
    operacion = precio * (descuento / 100)
    final = precio - operacion
    return final

p1 = float(input("Ingresa el precio del primer producto: "))
p2 = float(input("Ingresa el precio del segundo producto: "))
p3 = float(input("Ingresa el precio del tercer producto: "))

cobro1 = calcular_descuento(p1)
cobro2 = calcular_descuento(p2)
cobro3 = calcular_descuento(p3)

total = cobro1 + cobro2 + cobro3

print("El total a pagar con descuentos es:")
print(total)