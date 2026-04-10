tareas = []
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