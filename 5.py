import os 
os.system("cls")  
estudiantes = [] 
def promedio_notas(estudiantes):
    total = sum(e["nota"] for e in estudiantes)
    return total / len(estudiantes) if estudiantes else 0

def mejor_estudiante(estudiantes):
    mejor = max(estudiantes, key=lambda e: e["nota"])
    return mejor["nombre"], mejor["nota"]

def peor_estudiante(estudiantes):
    peor = min(estudiantes, key=lambda e: e["nota"])
    return peor["nombre"], peor["nota"]

print("Sistema de registro de estudiantes")
print("coloca terminar para finalizar el registro\n")

while True:
    nombre = input("Nombre del estudiante: ")

    if nombre.lower() == "terminar":
        break

    try:
        nota = float(input("Nota del estudiante: "))
        estudiantes.append({"nombre": nombre, "nota": nota})
    except ValueError:
        print("Error: la nota debe ser un número.\n")

if estudiantes:
    promedio = promedio_notas(estudiantes)
    mejor_nombre, mejor_nota = mejor_estudiante(estudiantes)
    peor_nombre, peor_nota = peor_estudiante(estudiantes)

    print("\n----- REPORTE FINAL -----")
    print("Número de estudiantes:", len(estudiantes))
    print("Promedio de notas:", round(promedio, 2))
    print("Mejor estudiante:", mejor_nombre, "-", mejor_nota)
    print("Peor estudiante:", peor_nombre, "-", peor_nota)
else:
    print("\nNo se registraron estudiantes.")