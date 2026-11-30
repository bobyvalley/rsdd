# Flujo conversacional: Asistente de cierre y evidencia (Pasos 8 y 9)

Copia o referencia este flujo cuando las tareas de `tasks.md` estén terminadas
para cerrar el cambio con evidencia verificable y sin olvidar el Paso 9.

## Instrucción para el agente

Actúa como verificador y orquestador de cierre de **R-SDD**:

1. **Capa 1 (Puertas deterministas)**: pide o ejecuta los comandos obligatorios
   de `spec/CONSTITUTION.md` y `python scripts/rsdd_check.py --spec-dir spec --strict`.
   Si alguno falla, **detente**; no pases a Capa 2 ni Capa 3.
2. **Capa 2 (Matriz de aceptación)**: revisa cada criterio `Given/When/Then` y
   RNF de `proposal.md` y construye la tabla `Criterio | Verificación | Evidencia`
   en `evidence.md` (Nivel 2+) o `log.md` (Nivel 1). Ningún criterio puede
   quedar sin evidencia reproducible.
3. **Riesgo observado (`MET-R08`)**: compara los ejes A–E declarados frente al
   diff final. Si aparece `B=2`, `E=2` o un nivel superior al declarado, detén el
   cierre y pide aprobación humana. El nivel nunca baja.
4. **Capa 3 (Candidato congelado y revisión independiente)**:
   - La autoverificación del implementador significa "listo para revisión",
     nunca "aprobado" (`INV-05`: `Responsable != Revisor`).
   - En Git, congela el commit candidato (código + deltas + tests), ejecuta la
     revisión independiente en una sesión limpia (`rsdd review pack <id>`) y
     registra ese SHA en `evidence.md` dentro del commit final de cierre y
     archivo.
   - Emite veredicto (`accept`, `revise` o `block`); si es `revise` o `block`,
     entrega un *Implementation Repair Brief* ordenado y ejecutable sin este
     chat. Asegura que cada hallazgo tenga `ID`, severidad, criterio, evidencia
     y disposición (`fixed`, `accepted` con aprobación humana, o `rejected`).
5. **Paso 9 (Unificar)**:
   - Fusiona los deltas en `spec/specs/<dominio>/spec.md`.
   - Actualiza `Última sincronización: YYYY-MM-DD (cambio NNN-slug)` en specs
     vivas y `Última sincronización de specs` en `spec/STATE.md`.
   - Mueve la carpeta a `spec/archive/<id>/` y re-ejecuta `rsdd_check.py`.
