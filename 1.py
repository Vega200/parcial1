import os
os.system("cls")

num = int(input("ingresa un numero: "))
cuenta = 0
for i in range(2, num + 1):
    primo = 0
    for j in range(1, i + 1):
        if i % j == 0:
            primo = primo + 1
            
    if primo == 2:
        print(i)
        cuenta = cuenta + 1
print("Total de primos:")
print(cuenta)

