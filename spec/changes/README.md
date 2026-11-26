# Cambios de método en curso

Aquí viven los cambios que modifican R-SDD. Cada cambio es una carpeta
`NNN-slug/` con:

| Archivo | Nivel | Obligatorio |
|---|---|---|
| `proposal.md` | 1+ | Sí |
| `tasks.md` | 1+ | Sí |
| `log.md` | 1+ | Sí |
| `design.md` | 2+ | Sí |
| `specs/<dominio>/spec.md` | 2+ | Sí (deltas) |

## Flujo

1. Copia las plantillas de `/templates` o usa el inicializador.
2. Clasifica el riesgo (A–E) en `proposal.md`.
3. Aclara las preguntas abiertas.
4. Si es Nivel 2+, añade diseño y deltas y pide aprobación.
5. Ejecuta las tareas y pasa las puertas.
6. Al cerrar, fusiona los deltas en `/spec/specs/`, mueve la carpeta a
   `/spec/archive/` y actualiza `STATE.md`.

## Estado

No hay cambios activos en este momento. El cambio fundacional está en
`/spec/archive/000-fundacion-rsdd/`.
