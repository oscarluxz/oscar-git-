import os

tareas = []

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def crear():
    tarea = input("Ingrese la tarea: ")
    tareas.append(tarea)
    print("Guardada")

def editar():
    if not tareas:
        print("No hay tareas")
        return
    for i in range(len(tareas)):
        print(i, tareas[i])
    i = int(input("Índice: "))
    tareas[i] = input("Nueva: ")
    print("Editada")

def eliminar():
    if not tareas:
        print("No hay tareas")
        return
    for i in range(len(tareas)):
        print(i, tareas[i])
    i = int(input("Índice: "))
    tareas.pop(i)
    print("Eliminada")

def ver():
    print("Tareas:", tareas)

while True:
    limpiar()
    print("==== GESTOR DE TAREAS ====")
    print("1. Crear  2. Editar  3. Eliminar  4. Ver  5. Salir")

    try:
        op = int(input("Opción: "))

        if op == 1: crear()
        elif op == 2: editar()
        elif op == 3: eliminar()
        elif op == 4: ver()
        elif op == 5: break
        else: print("Opción inválida")

    except:
        print("Error")

    input("ENTER para continuar")