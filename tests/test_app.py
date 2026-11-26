
import pytest

from app import add_task, list_tasks, complete_task


def test_add_task():
    tasks = []

    task = add_task(tasks, "Estudiar Jenkins")

    assert task["description"] == "Estudiar Jenkins"
    assert task["completed"] is False
    assert len(tasks) == 1


def test_add_empty_task():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_list_tasks():
    tasks = []

    add_task(tasks, "Crear proyecto")
    add_task(tasks, "Ejecutar pruebas")

    assert len(list_tasks(tasks)) == 2


def test_complete_task():
    tasks = []

    add_task(tasks, "Configurar pipeline")

    result = complete_task(tasks, 0)

    assert result is True
    assert tasks[0]["completed"] is True


def test_complete_invalid_task():
    tasks = []

    result = complete_task(tasks, 5)

    assert result is False
