"""Servicio ligero de gestión de tareas en biblioteca estándar (ejemplo R-SDD)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TodoItem:
    id: int
    title: str
    completed: bool = False


class TodoService:
    """Gestiona tareas en memoria cumpliendo TODO-R01..TODO-R04."""

    def __init__(self) -> None:
        self._items: dict[int, TodoItem] = {}
        self._next_id = 1

    def create(self, title: str) -> TodoItem:
        clean = title.strip()
        if not clean:
            raise ValueError("El título de la tarea no puede estar vacío")
        if len(clean) > 100:
            raise ValueError("El título no puede superar los 100 caracteres")
        item = TodoItem(id=self._next_id, title=clean, completed=False)
        self._items[item.id] = item
        self._next_id += 1
        return item

    def complete(self, todo_id: int) -> TodoItem:
        if todo_id not in self._items:
            raise KeyError(f"No existe la tarea {todo_id}")
        self._items[todo_id].completed = True
        return self._items[todo_id]

    def list_todos(self, *, completed: bool | None = None) -> list[TodoItem]:
        items = list(self._items.values())
        if completed is None:
            return items
        return [item for item in items if item.completed is completed]

    def delete(self, todo_id: int) -> None:
        if todo_id not in self._items:
            raise KeyError(f"No existe la tarea {todo_id}")
        del self._items[todo_id]
