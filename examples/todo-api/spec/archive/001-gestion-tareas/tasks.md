# TASKS — [001-gestion-tareas] Implementación inicial de todo-api

- [x] T01  Implementar `TodoService` (`create`, `complete`, `list_todos`, `delete`)
      Cubre: [TODO-R01, TODO-R02, TODO-R03, TODO-R04]
      Verificación: `python -m unittest discover -s tests -p "test_*.py" -v`
      Dependencias: [Ninguna]
      Asignable a: [backend]
      Estado: DONE

- [x] T02  Añadir suite de 6 tests unitarios reales en `tests/test_todo_service.py`
      Cubre: [TODO-R01, TODO-R02, TODO-R03, TODO-R04]
      Verificación: 6 tests en verde
      Dependencias: [T01]
      Asignable a: [testing]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/001-gestion-tareas`
- [x] `STATE.md` actualizado
