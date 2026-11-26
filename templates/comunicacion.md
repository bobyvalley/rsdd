<!-- R-SDD · Plantilla: formatos de comunicación agente ↔ humano -->

# Formatos de comunicación

Estandarizar los mensajes elimina respuestas largas y permite decidir en
segundos.

## A. Pregunta de escalado (NEEDS_CONTEXT / BLOCKED)

```text
[ESCALADO — NEEDS_CONTEXT | BLOCKED] Cambio: [NNN-slug] | Tarea: [TXX]

Contexto: [Situación en exactamente una línea].
Pregunta: [Qué decisión concreta necesitas del humano].
Opciones:
  A) [Opción 1] — Pro: [...] | Contra: [...]
  B) [Opción 2] — Pro: [...] | Contra: [...]
Recomendación del agente: [Opción X] porque [razón técnica o de riesgo en 1
línea].
```

## B. Cierre de sesión / handoff

```text
[HANDOFF DE SESIÓN] Cambio: [NNN-slug] | Nivel: [N]

Estado global: [DONE | IN_PROGRESS | BLOCKED]
Tareas completadas: [T01, T02] | Siguiente tarea: [T03]
Puertas deterministas: [lint: OK | tests dominio: OK | integración: OK | arch: OK]
Avisos (DONE_WITH_CONCERNS): [Ninguno | resumen + referencia a log.md]
Archivos de estado actualizados: [tasks.md, log.md, STATE.md]
```

## C. Cierre de tarea

```text
[TAREA COMPLETADA] Cambio: [NNN-slug] | Tarea: [TXX] | Estado: [DONE |
DONE_WITH_CONCERNS]

Requisito cubierto: [DOM-RXX]
Verificación: [comando y resultado]
Archivos modificados: [rutas]
Siguiente acción: [TYY o decisión humana necesaria]
```

## D. Revisión independiente

```text
[REVISIÓN] Cambio: [NNN-slug] | Revisor: [nombre/rol]

Resultado: [APROBADO | CAMBIOS SOLICITADOS | BLOQUEADO]

Contra spec:
- [Cumple / no cumple] [DOM-RXX] — [evidencia]
Contra constitución:
- [Cumple / no cumple] [regla] — [evidencia]
Riesgos no tratados: [Ninguno | lista]
Deuda registrada: [Sí/No — referencia a log.md]
```
