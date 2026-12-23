import json
import os

ARCHIVO = "tareas.json"

def cargar():
    if os.path.exists(ARCHIVO):
        return json.load(open(ARCHIVO))
    return []

def guardar(tareas):
    json.dump(tareas, open(ARCHIVO, "w"))

def menu():
    tareas = cargar()
    while True:
        print("\n--- GESTOR DE TICKETS ---")
        print("1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Marcar como hecha")
        print("4. Salir")
        op = input("> ")
        
        if op == "1":
            for i,t in enumerate(tareas):
                estado = "✅" if t["hecha"] else "❌"
                print(f"{i}. {estado} {t['titulo']} - {t['prioridad']}")
        elif op == "2":
            titulo = input("Titulo: ")
            prioridad = input("Prioridad Baja/Media/Alta: ")
            tareas.append({"titulo": titulo, "prioridad": prioridad, "hecha": False})
            guardar(tareas)
            print("Tarea agregada!")
        elif op == "3":
            i = int(input("Numero de tarea: "))
            tareas[i]["hecha"] = True
            guardar(tareas)
            print("Hecha!")
        elif op == "4": break

menu()
