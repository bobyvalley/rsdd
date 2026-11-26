# 04 — El ciclo de nueve pasos

El ciclo es idéntico en todos los niveles. Lo que cambia es la profundidad de los
artefactos y las puertas que se activan.

```mermaid
flowchart TD
  L["1. LEER<br/>Constitución + estado + specs afectadas"] --> P["2. PROPONER<br/>Clasificar A–E + proposal + criterios"]
  P --> A["3. ACLARAR<br/>Preguntas abiertas a cero"]
  A --> D["4. DISEÑAR (N2+)<br/>design + deltas + ADR"]
  D --> PL["5. PLANIFICAR<br/>tasks con trazabilidad"]
  PL --> AP["6. APROBAR<br/>Puerta humana"]
  AP --> E["7. EJECUTAR<br/>1 tarea → puertas → estado"]
  E --> V["8. VERIFICAR<br/>3 capas"]
  V --> U["9. UNIFICAR<br/>fusionar deltas + archivar + STATE"]
  U --> L
```

## Paso 1 — Leer

**Actividad.** Lee `CONSTITUTION.md`, `STATE.md` y **solo** las specs vivas y
contratos de los dominios afectados.

**Regla de paso.** Nunca empieces sin esto. Si no sabes qué dominios toca la
petición, primero acótala.

**Salida.** Comprensión del contexto mínimo y lista preliminar de dominios.

**Error típico.** Cargar todo el repositorio "para tener contexto". Eso degrada
la atención y aumenta el coste sin mejorar la decisión.

## Paso 2 — Proponer

**Actividad.** Clasifica el nivel con los ejes A–E y crea
`/spec/changes/<id>/proposal.md` con:

- por qué y qué cambia;
- clasificación y justificación;
- impacto y reversibilidad;
- criterios Given/When/Then;
- fuera de alcance;
- preguntas abiertas.

**Regla de paso.** Si el nivel es 0, no hace falta propuesta: documenta el cambio
en el commit y actualiza la spec si cambia comportamiento.

**Salida.** Propuesta con nivel y criterios.

## Paso 3 — Aclarar

**Actividad.** El agente lista todo lo que no sabe; el humano responde. Las
preguntas deben ser concretas y con opciones.

**Regla de paso.** **Mientras haya preguntas abiertas, no se pasa al Paso 4.**
No se diseña sobre suposiciones.

**Salida.** `proposal.md` con preguntas a cero y estado `APPROVED` (o lista para
aprobación).

## Paso 4 — Diseñar (Nivel 2+)

**Actividad.** Redacta `design.md`, los deltas en `changes/<id>/specs/` y las
ADRs que correspondan.

**Regla de paso.** El diseño debe respetar la constitución. Si la contradice,
primero se cambia la constitución vía ADR, no se ignora.

**Salida.** Diseño técnico, deltas y ADRs.

**Nivel 1.** Solo si hay una decisión técnica relevante; si no, se omite.

## Paso 5 — Planificar

**Actividad.** Redacta `tasks.md` con tareas atómicas:

- 1 tarea = 1 commit o PR revisable;
- requisito cubierto (`Cubre:`);
- método de verificación (`Verificación:`);
- dependencias;
- asignable;
- estado.

**Regla de paso.** Ninguna tarea sin requisito y verificación. Si hay más de
15–20 tareas, divide el cambio.

**Salida.** Plan de tareas trazable.

## Paso 6 — Aprobar

**Actividad.** Puerta de aprobación humana según el nivel:

| Nivel | Qué se aprueba |
|---|---|
| 0 | Nada; revisión estándar de PR |
| 1 | Propuesta (o bloqueo si hay ambigüedad) |
| 2 | `proposal.md`, `design.md` y deltas **antes de codificar** |
| 3 | Por fase: PRD, arquitectura y plan de fase |

**Regla de paso.** Sin aprobación no se escribe código de producción en Nivel 2+.

**Salida.** Aprobación registrada (comentario de PR, firma o estado `APPROVED`).

## Paso 7 — Ejecutar

**Actividad.** Por cada tarea:

1. implementar;
2. ejecutar las puertas deterministas;
3. marcar el estado.

**Regla de paso.** Si falla, se corrige el código, **nunca** los tests de
aceptación ni la spec. Si falla 2–3 veces seguidas, se escala (`BLOCKED`).

**Salida.** Tareas `DONE` o `DONE_WITH_CONCERNS`, con evidencia de puertas.

En Nivel 2+, el expediente `evidence.md` se rellena durante la ejecución, no al
final: candidato, puertas, matriz de aceptación, supuestos y riesgo observado.

## Paso 8 — Verificar

**Actividad.** Tres capas secuenciales:

1. **Capa 1**: todas las puertas deterministas en verde.
2. **Capa 2**: todos los escenarios Given/When/Then y RNF pasan, con fila en la
   matriz de aceptación y evidencia reproducible.
3. **Capa 3**: revisión independiente (humano o agente revisor sin contexto de
   implementación) sobre un candidato congelado y con hallazgos trazables.

**Regla de paso.** Si una capa falla, no se avanza a la siguiente.

**Salida.** Evidencia de verificación y revisión.

## Paso 9 — Unificar

**Actividad.**

1. Compara plan y resultado.
2. Registra desviaciones y deuda en `log.md`.
3. Fusiona los deltas en `/spec/specs/`.
4. Completa la evidencia: candidato, matriz, hallazgos, riesgo observado y unificación.
5. Mueve el cambio a `/spec/archive/`.
6. Actualiza `STATE.md` y la fecha de sincronización de las specs vivas.
7. Actualiza `CHANGELOG.md` si el cambio afecta al método o a una versión.

**Regla de paso.** El Paso 9 es **innegociable**. Es el que más se olvida y el
que sostiene el método.

**Salida.** Spec viva actualizada, cambio archivado, estado actualizado.

## Notas críticas

### Cambios abandonados

Si un cambio se cancela:

1. Anota el motivo en `log.md`.
2. Marca el estado como `ABANDONED`.
3. Mueve la carpeta a `/spec/archive/`.

Nunca se deja colgado en `/changes`.

### Hotfixes de emergencia

Si se parchea producción saltándose el ciclo:

- Plazo máximo de reconciliación: **24–48 horas**.
- Actualizar la spec viva.
- Añadir un test de regresión.
- Crear una ADR si hubo una decisión técnica relevante.
- Escribir un postmortem breve.
- Actualizar `STATE.md`.

### Cambios que crecen

Si durante la ejecución el cambio revela más alcance del previsto:

1. Detente.
2. Reescala el nivel si aplica.
3. Divide en cambios más pequeños.
4. No conviertas un Nivel 1 en un Nivel 3 encubierto.

## Criterios de salida por paso

| Paso | No puedes pasar si... |
|---|---|
| 1 | No has leído constitución, estado y specs afectadas |
| 2 | No hay nivel ni criterios verificables |
| 3 | Quedan preguntas abiertas |
| 4 | El diseño contradice la constitución sin ADR |
| 5 | Hay tareas sin requisito o sin verificación |
| 6 | Falta aprobación humana en Nivel 2+ |
| 7 | Alguna tarea no tiene puertas en verde |
| 8 | Alguna de las tres capas no está completa |
| 9 | Quedan deltas sin fusionar o el cambio no está archivado |

## El ciclo en una frase

**Lee poco, propón claro, aclara todo, diseña lo justo, planifica trazable,
aprueba antes de codificar, ejecuta una tarea cada vez, verifica en capas y
cierra fusionando.**
