# SPEC VIVA — Dominio: Todos

Owner del dominio: Roberto Lavalle
Última sincronización: 2026-11-28 (cambio 001-gestion-tareas)

## 1. Propósito y fronteras

- **Qué resuelve**: creación, completado, filtrado y borrado en memoria de
  tareas con validación de título.
- **Qué NO pertenece**: persistencia en base de datos ni autenticación.

## 2. Requisitos funcionales y escenarios

### [TODO-R01] Creación de tareas con validación de título

Descripción: crea una tarea pendiente asignando identificador secuencial si el
título tiene entre 1 y 100 caracteres tras recortar espacios.

- Escenario: creación válida
  - Given un servicio de tareas inicializado sin elementos
  - When se crea una tarea con título válido no vacío
  - Then devuelve la tarea con identificador positivo y estado pendiente

- Escenario: título inválido
  - Given un servicio de tareas inicializado
  - When se intenta crear una tarea con título vacío o mayor a 100 caracteres
  - Then lanza `ValueError` sin almacenar la tarea

### [TODO-R02] Completado de tareas existentes

Descripción: marca una tarea existente como completada a partir de su
identificador.

- Escenario: completar tarea existente
  - Given una tarea pendiente registrada con identificador conocido
  - When se invoca `complete` con ese identificador
  - Then la tarea pasa a estado completado (`completed=True`)

- Escenario: completar tarea inexistente
  - Given un identificador que no existe en el servicio
  - When se invoca `complete` con ese identificador
  - Then lanza `KeyError` indicando que no existe

### [TODO-R03] Listado y filtrado por estado

Descripción: devuelve todas las tareas o filtra por estado `completed`.

- Escenario: filtrado por estado completado
  - Given dos tareas donde solo una está marcada como completada
  - When se lista filtrando por `completed=True` o `completed=False`
  - Then devuelve únicamente las tareas que coinciden con el filtro

### [TODO-R04] Eliminación de tareas

Descripción: elimina una tarea existente o lanza `KeyError` si no existe.

- Escenario: eliminar tarea existente
  - Given una tarea registrada en el servicio
  - When se invoca `delete` con su identificador
  - Then la tarea deja de aparecer en el listado

## 3. Reglas de negocio e invariantes

- [INV-01] Ninguna tarea almacenada puede tener título vacío ni superior a 100 caracteres.
- [INV-02] Los identificadores asignados son únicos y crecientes.

## 4. Requisitos no funcionales (RNF)

- [TODO-NF01] La creación de 100 tareas en memoria debe completarse en menos de 500 ms.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 001-gestion-tareas | 2026-11-28 | Implementación inicial del servicio `todo-api` y sus tests |
