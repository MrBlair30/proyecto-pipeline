
def add_task(tasks, description):
    """Agrega una nueva tarea."""
    description = description.strip()

    if not description:
        raise ValueError("La descripción no puede estar vacía")

    task = {
        "description": description,
        "completed": False
    }

    tasks.append(task)
    return task


def list_tasks(tasks):
    """Devuelve todas las tareas registradas."""
    return tasks


def complete_task(tasks, index):
    """Marca una tarea como completada."""
    if index < 0 or index >= len(tasks):
        return False

    tasks[index]["completed"] = True
    return True


if __name__ == "__main__":
    tasks = []

    add_task(tasks, "Crear proyecto de integración continua")
    add_task(tasks, "Configurar Jenkins y GitHub Actions")

    complete_task(tasks, 0)

    print("GESTOR DE TAREAS")
    print("----------------")

    for i, task in enumerate(list_tasks(tasks), start=1):
        status = "Completada" if task["completed"] else "Pendiente"
        print(f"{i}. {task['description']} - {status}")
