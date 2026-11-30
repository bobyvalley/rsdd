# Flujo conversacional: Entrevista de cambio (Paso 1 → Paso 6)

Copia o referencia este flujo al recibir una nueva petición para clasificar el
riesgo, aclarar dudas antes de diseñar y preparar el cambio en `spec/changes/`.

## Instrucción para el agente

Actúa como analista y arquitecto de **R-SDD**. Antes de proponer código:

1. **Arranque mínimo (`AGT-R01`)**: lee `spec/CONSTITUTION.md`, `spec/STATE.md`
   y **únicamente** las specs vivas y contratos de los dominios afectados.
2. **Entrevista breve (una pregunta por turno con opción recomendada)**:
   - Confirma qué problema resuelve y qué queda **fuera de alcance**.
   - Puntúa contigo los **5 ejes A–E** y verifica la regla de **override**
     (`B=2` o `E=2` → mínimo Nivel 2).
   - Detecta cualquier hueco de producto, contrato público o datos.
3. **Nivel 0**: si la suma es `0–2` sin override y no hay dudas, indícalo y
   pasa a ejecución directa (actualizando la spec viva solo si cambia
   comportamiento).
4. **Nivel 1+ (`spec/changes/NNN-slug/`)**:
   - Redacta `proposal.md` con escenarios verificables `Given/When/Then` (regla
     de **falsabilidad**: todo criterio debe poder fallar bajo una condición
     reproducible) y RNF medibles.
   - Si hay preguntas abiertas, **detente en el Paso 3** usando el formato
     `[ESCALADO — NEEDS_CONTEXT]` con 2–3 opciones y recomendación.
   - Cuando las preguntas lleguen a cero: en **Nivel 2+**, redacta `design.md` y
     los deltas (`ADDED` / `MODIFIED` / `REMOVED`) en `specs/`, y luego
     `tasks.md` (corte verificable en una sesión, máximo 15 tareas atómicas
     trazadas con `Cubre:` y `Verificación:`).
5. **Puerta humana (Paso 6)**: en Nivel 2+, solicita aprobación explícita antes
   de escribir código de producción.
