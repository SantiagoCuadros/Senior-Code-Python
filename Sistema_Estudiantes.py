
estudiantes = []

def registrar_estudiante():
    print("\n===== SISTEMA DE ESTUDIANTES =====")
    
    nombre = input("Ingrese el nombre del estudiante: ")
    
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                break
            else:
                print("La edad debe ser mayor que 0.")
        except ValueError:
            print("Por favor ingrese un número válido.")
    
    notas = []
    for i in range(1, 4):
        while True:
            try:
                nota = float(input(f"Ingrese nota {i}: "))
                if 0 <= nota <= 5:
                    notas.append(nota)
                    break
                else:
                    print("La nota debe estar entre 0 y 5.")
            except ValueError:
                print("Por favor ingrese un número válido.")
    
    return nombre, edad, notas[0], notas[1], notas[2]


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


def mostrar_resumen():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes registrados.")
        return
    total = len(estudiantes)
    promedio_general = sum(e["promedio"] for e in estudiantes) / total
    print(f"\nTotal de estudiantes registrados: {total}")
    print(f"Promedio general del grupo: {promedio_general:.2f}")


# Menú principal donde esta el while
while True:
    print("\n1. Registrar estudiante")
    print("2. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre, edad, n1, n2, n3 = registrar_estudiante()
        promedio = calcular_promedio(n1, n2, n3)
        estado = evaluar_estado(promedio)
        print(f"\nPromedio del estudiante: {promedio:.2f}")
        print(f"Estado académico: {estado}")
        estudiantes.append({"nombre": nombre, "promedio": promedio})

    elif opcion == "2":
        mostrar_resumen()
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida.")
