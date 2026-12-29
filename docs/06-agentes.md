# 06 — Protocolo para agentes de IA

R-SDD está diseñado para que un agente pueda trabajar sin supervisión constante,
pero con límites claros. El objetivo no es "autonomía total", sino **autonomía
con gobierno**.

## 1. Protocolo de arranque

Antes de proponer o editar:

1. Lee `CONSTITUTION.md` y `STATE.md`.
2. Identifica los dominios afectados.
3. Lee **solo** sus specs vivas y contratos.
4. Clasifica el trabajo con los ejes A–E.
5. Si es Nivel 1+, trabaja dentro de `/spec/changes/<id>/`.
6. Si hay preguntas abiertas, detente y pregunta.

**Nunca** cargues todo `/spec` por defecto. El contexto se selecciona.

## 2. Estados de tarea

| Estado | Significado y acción |
|---|---|
| `DONE` | Completada y verificada contra todos sus criterios y puertas. |
| `DONE_WITH_CONCERNS` | Completada, pero hay deuda, riesgo o supuesto que un humano debe revisar. Se registra en `log.md`. |
| `NEEDS_CONTEXT` | Falta información de producto o negocio. Se detiene y se registra pregunta concreta en `STATE.md` o `proposal.md`. |
| `BLOCKED` | Imposible continuar por dependencia, fallo externo, contradicción en la spec o test incompatible. |

Estos cuatro estados son obligatorios en el reporte de cierre.

## 2.1 Supuestos y decisiones

Todo supuesto material se registra en `log.md` o en `evidence.md` con evidencia,
riesgo y reversibilidad. Si afecta a producto, datos, API, seguridad o es
irreversible, el agente se detiene y pregunta antes de implementarlo. Un supuesto
desmentido se corrige en la evidencia y se informa del impacto.

## 3. Fronteras de autonomía

### El agente PUEDE decidir solo

- Detalles de implementación dentro de la arquitectura y el stack aprobados.
- Nombres internos y organización de archivos dentro del módulo.
- Tests unitarios adicionales (sin tocar los de aceptación).
- Refactors locales que no cambien comportamiento ni contratos.

### El agente DEBE preguntar

- Cualquier comportamiento de producto no escrito en la spec.
- Contradicciones entre spec, constitución, tests o código existente.
- Cambios en contratos públicos, modelo de datos o dependencias nuevas.
- Acciones irreversibles o con impacto en seguridad, datos o dinero.
- Si una tarea falla la verificación 2–3 veces seguidas.
- Si aparece un riesgo no previsto que obligue a reescalar.

## 3.1 Computar en lugar de predecir y ejecución atómica

- **Computar antes que predecir**: para cualquier transformación mecánica (scaffolding, validación de esquemas, codemods, compilación de manifiestos o formateo), invoca herramientas o scripts deterministas (`rsdd`, linters, compiladores) en lugar de generar el resultado token a token.
- **Puerta previa al Paso 7**: antes de escribir código, valida la completitud del cambio con `rsdd change ready-check <id>`.
- **Ejecución atómica con feedback real**: ejecuta una tarea cada vez, valida contra `stdout`/`stderr` real de las puertas de Capa 1 y corrige fallos puntuales antes de avanzar (deteniéndote en `BLOCKED` tras 2–3 fallos consecutivos).

### El agente tiene PROHIBIDO

- Modificar specs o tests de aceptación para hacer pasar una prueba.
- Hacer push directo a ramas protegidas o desplegar sin aprobación.
- Introducir secretos, credenciales o datos reales en código, tests o logs.
- Ejecutar comandos destructivos fuera de su entorno aislado.
- Aprobar su propio trabajo.
- Inventar requisitos o completar huecos de producto por su cuenta.

## 4. Roles en un equipo de agentes

En equipos con varios agentes, separa responsabilidades con mínimo privilegio y
ejecución en entorno aislado.

| Rol | Responsabilidad | Permisos de escritura |
|---|---|---|
| **Analista** | Convierte la petición en `proposal.md`, criterios y preguntas. | `proposal.md` |
| **Arquitecto** | Redacta `design.md`, deltas y ADRs. Valida contra la constitución. | `design.md`, deltas, `/decisions` |
| **Planificador** | Descompone en tareas atómicas trazadas. | `tasks.md` |
| **Implementador** | Ejecuta una tarea cada vez hasta pasar las puertas. | Solo código de su alcance (nunca `/spec` ni tests de aceptación) |
| **Testing** | Traduce escenarios y RNF a tests automatizados, sin ver la implementación. | Suite de aceptación e integración |
| **Revisor** | Audita contra spec, deltas y constitución con contexto limpio. | Solo lectura y comentarios |
| **Orquestador** | Lee `STATE.md`, asigna tareas sin colisiones, gestiona bloqueos. | `STATE.md`, `log.md`, ramas |

En equipos pequeños, una persona o un agente puede asumir varios roles, pero
**nunca** debe escribir el código, editar los tests de aceptación y aprobar el
mismo PR.

## 5. Mínimo privilegio y sandbox

- Cada agente escribe solo en su ámbito.
- `proposal.md` permite declarar opcionalmente `Red (opcional)` (`none` | `local` | `restricted`) y `Comandos permitidos (opcional)` para que un runtime externo aplique mínimo privilegio en su sandbox vía `rsdd change export`. `Comandos permitidos` admite listas en una línea, sub-viñetas o continuaciones sangradas (espacios o tabuladores) con comillas invertidas y separadores `,`, `.`, `y` o `and`; las continuaciones sin comillas invertidas se ignoran de forma intencionada.
- El implementador no puede editar `/spec` ni tests de aceptación.
- El acceso a secretos es explícito y temporal.
- Los comandos destructivos se ejecutan solo en entornos aislados.
- Las ramas protegidas requieren revisión y aprobación humana.
- Los agentes no despliegan sin una puerta humana.

## 6. Orquestación de varios agentes

El orquestador:

1. Lee `STATE.md` y detecta cambios activos.
2. Asigna tareas por dominio para evitar colisiones.
3. Mantiene la lista de bloqueos y dependencias.
4. Escala al humano lo que no puede resolver.
5. Actualiza `STATE.md` al cerrar la sesión.

Regla: **un dominio, un cambio activo**. Si dos cambios tocan la misma spec viva
en paralelo, se coordina el orden de fusión en `STATE.md`.

## 7. Comunicación agente ↔ humano

### Formato de escalado

```text
[ESCALADO — NEEDS_CONTEXT | BLOCKED] Cambio: [NNN-slug] | Tarea: [TXX]

Contexto: [situación en una línea].
Pregunta: [decisión concreta que necesitas].
Opciones:
  A) [Opción 1] — Pro: [...] | Contra: [...]
  B) [Opción 2] — Pro: [...] | Contra: [...]
Recomendación del agente: [Opción X] porque [razón en una línea].
```

### Formato de handoff de sesión

```text
[HANDOFF DE SESIÓN] Cambio: [NNN-slug] | Nivel: [N]

Estado global: [DONE | IN_PROGRESS | BLOCKED]
Tareas completadas: [T01, T02] | Siguiente tarea: [T03]
Puertas deterministas: [lint: OK | tests dominio: OK | integración: OK | arch: OK]
Avisos (DONE_WITH_CONCERNS): [Ninguno | resumen + referencia a log.md]
Archivos de estado actualizados: [tasks.md, log.md, STATE.md]
```

### Formato de cierre de tarea

1. Estado (`DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`).
2. Puertas ejecutadas (comando y resultado).
3. Archivos modificados.
4. Siguiente acción o decisión humana requerida.
5. Referencia a la evidencia y, en Nivel 2+, al `evidence.md`.

## 8. Prompts que funcionan

Un buen prompt de arranque:

```text
Sigue AGENTS.md y R-SDD.
1. Lee spec/CONSTITUTION.md y spec/STATE.md.
2. Para esta petición, identifica los dominios afectados y lee solo sus specs.
3. Clasifica el cambio con los ejes A–E y muéstrame la puntuación.
4. No escribas código todavía. Si hay preguntas abiertas, lístalas.
```

Un buen prompt de ejecución:

```text
Ejecuta solo la tarea T03 de spec/changes/001-slug/tasks.md.
Antes de empezar, repite el requisito que cubre y la verificación.
Al terminar, ejecuta las puertas de CONSTITUTION.md y reporta con el formato de
cierre. No modifiques specs ni tests de aceptación.
```

## 9. Antipatrones de agentes

| Antipatrón | Por qué es grave | Corrección |
|---|---|---|
| El agente "completa" requisitos | Producto inventado | `NEEDS_CONTEXT` y pregunta |
| El agente ajusta tests para pasar | Verde falso | Prohibición + revisión independiente |
| El mismo agente implementa, testea y aprueba | Sin separación de poderes | Roles separados o revisor limpio |
| Contexto gigante en cada prompt | Coste y distracción | Cargar solo lo afectado |
| El agente despliega "porque estaba listo" | Riesgo operativo | Puerta humana obligatoria |
| El agente ignora la constitución | Deuda arquitectónica | Revisión contra constitución |
| El agente no actualiza el estado | Pérdida de continuidad | `STATE.md` obligatorio al cerrar |

## 10. Regla de oro

**El agente propone; el humano decide lo irreversible.** Todo lo demás puede
delegarse con límites claros y puertas automáticas.
