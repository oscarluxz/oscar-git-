import os

tareas = []

while True:
    os.system("cls" if os.name == "nt" else "clear")

    print("==== GESTOR DE TAREAS ====")
    print("1. Crear tarea")
    print("2. Editar tarea")
    print("3. Eliminar tarea")
    print("4. Ver tareas")
    print("5. Salir")

    try:
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            tarea = input("Ingrese la tarea que va a realizar: ")
            tareas.append(tarea)
            print("Guardada de forma exitosa")
            input("Presione ENTER para continuar")

        elif opcion == 2:
            if len(tareas) == 0:
                print("No hay tareas")
            else:
                for i in range(len(tareas)):
                    print(i, tareas[i])

                i = int(input("Seleccione índice: "))
                tareas[i] = input("Nueva tarea: ")
                print("Tarea editada")
            input("Presione ENTER para continuar")

        elif opcion == 3:
            if len(tareas) == 0:
                print("No hay tareas")
            else:
                for i in range(len(tareas)):
                    print(i, tareas[i])

                i = int(input("Seleccione índice: "))
                tareas.pop(i)
                print("Tarea eliminada")
            input("Presione ENTER para continuar")

        elif opcion == 4:
            print("Tareas:", tareas)
            input("Presione ENTER para continuar")

        elif opcion == 5:
            print("Saliendo...")
            break

        else:
            print("Opción inválida")
            input("Presione ENTER para continuar")

    except:
        print("Error, ingrese un número válido")
        input("Presione ENTER para continuar")