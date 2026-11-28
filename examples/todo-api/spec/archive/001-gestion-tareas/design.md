# DESIGN — [001-gestion-tareas] Implementación inicial de todo-api

## 1. Enfoque técnico

Clase `TodoService` en `src/todo_service.py` usando `dataclass` `TodoItem` y
almacenamiento en diccionario en memoria (`dict[int, TodoItem]`).

## 6. Riesgos técnicos y rollback

- Sin dependencias externas; rollback inmediato eliminando el módulo.
