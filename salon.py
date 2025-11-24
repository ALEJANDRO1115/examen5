
# Programa para gestionar calificaciones de un grupo

# Preguntar al usuario
num_estudiantes = int(input("¿Cuántos estudiantes tiene el grupo? "))
num_materias = int(input("¿Cuántas materias tiene el grupo? "))

# Crear matriz de calificaciones
matriz = []
for i in range(num_estudiantes):
    fila = []
    print(f"\n--- Estudiante {i+1} ---")

        calificacion = float(input(f"Calificación en materia {j+1} (0-100): "))
        fila.append(calificacion)
    matriz.append(fila)

# Calcular promedios por estudiante
print("\n Promedio por estudiante:")
for i in range(num_estudiantes):
    promedio = sum(matriz[i]) / num_materias
    print(f"Estudiante {i+1}: {promedio:.2f}")

# Calcular promedios por materia
print("\n Promedio por materia:")
for j in range(num_materias):
    suma = 0
    for i in range(num_estudiantes):
        suma += matriz[i][j]
    promedio = suma / num_estudiantes
    print(f"Materia {j+1}: {promedio:.2f}")

# Calificación más alta y más baja
max_calificacion = max(max(fila) for fila in matriz)
min_calificacion = min(min(fila) for fila in matriz)

print("\ Resultados generales:")
print(f"Calificación más alta: {max_calificacion}")
print(f"Calificación más baja: {min_calificacion}")
for j in range(num_materias): 
    suma=0
    for i in range(num_estudiantes):
        calificacion=matriz[i][j]
        suma+=calificacion
        promedio=suma/num_estudiantes
        print(f"Materia {j+1}: {promedio:.2f}")
        for i in range (num_estudiantes):
            promedio=sum(matriz[i])/num_materias
            print(f"Estudiante {i+1}: {promedio:.2f}")
            for i in range(num_estudiantes):
                fila=[]
                print(f" -- estudiantes {i+1}")
                

                
