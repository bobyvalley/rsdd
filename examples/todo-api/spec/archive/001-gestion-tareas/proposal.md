# PROPOSAL — [001-gestion-tareas] Implementación inicial de todo-api

Autor: Roberto Lavalle | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué

Proveer un ejemplo ejecutable completo de R-SDD con código Python estándar,
tests reales y trazabilidad hasta `evidence.md`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Un dominio (`todos`) |
| B. Reversibilidad | 1 | Código nuevo en ejemplo |
| C. Incertidumbre | 0 | Requisitos claros |
| D. Personas | 1 | Adoptantes del ejemplo |
| E. Exposición | 1 | Ejemplo público sin secretos |
| **Total y nivel** | **4 → Nivel 2** | Elevado a Nivel 2 para demostrar `evidence.md` completo |

## 4. Impacto y riesgo

- Dominios afectados: `todos`.
- Rutas permitidas (opcional):
  - `src/`
  - `tests/`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [TODO-R01] Creación y validación de título entre 1 y 100 caracteres.
- [TODO-R02] Completado de tareas y error `KeyError` en ID inexistente.
- [TODO-R03] Listado y filtrado por estado `completed`.
- [TODO-R04] Eliminación de tareas y error `KeyError` en ID inexistente.
- RNF: 100 creaciones en menos de 500 ms (`TODO-NF01`).

## 6. Fuera de alcance de este cambio

- Persistencia en disco o servidor HTTP.

## 7. Preguntas abiertas

Ninguna.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.
