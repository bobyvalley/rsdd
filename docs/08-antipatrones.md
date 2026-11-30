# 08 — Antipatrones

Los antipatrones son formas previsibles de romper R-SDD. Cada uno incluye
síntoma, consecuencia y corrección.

## 1. Especificar de más

**Síntoma.** La propuesta tarda más que la implementación en Nivel 0–1.

**Consecuencia.** El equipo percibe el método como burocracia y lo abandona.

**Corrección.** Aplica el nivel correcto. Si es Nivel 0, no hay propuesta.

## 2. Saltarse el Paso 9

**Síntoma.** Cambios cerrados sin fusionar deltas; specs desactualizadas.

**Consecuencia.** La spec deja de ser fuente de verdad; todo el método pierde
sentido.

**Corrección.** El cierre es parte de la definición de done. Sin fusión y
archivo, el cambio no está terminado.

## 3. Constitución enciclopédica

**Síntoma.** 200 reglas que nadie lee.

**Consecuencia.** Se ignoran todas; las importantes pierden autoridad.

**Corrección.** Máximo 1–2 páginas. Separa obligatorio (bloquea merge) de
recomendado. Mejor 20 reglas cumplidas que 200 ignoradas.

## 4. Volcar todo el contexto

**Síntoma.** Pegar todo `/spec` en cada prompt.

**Consecuencia.** Degradación de atención, coste alto y respuestas peores.

**Corrección.** Protocolo de arranque: solo constitución, estado y specs
afectadas.

## 5. Cambios gigantes

**Síntoma.** `tasks.md` con 40 tareas y un PR de 5.000 líneas.

**Consecuencia.** Revisión superficial, riesgo alto, imposible de revertir.

**Corrección.** Si supera 15–20 tareas, divide el cambio. Trocea por dominio o
por fase.

## 6. Criterios vagos

**Síntoma.** "Debe ser rápido", "debe ser usable", "debe quedar bien".

**Consecuencia.** No se puede verificar; la aceptación es subjetiva.

**Corrección.** Métricas concretas: p95, tasa de error, tiempo de tarea,
cobertura de escenarios. Aplica la **regla de falsabilidad**: *un criterio de
aceptación que no puede fallar bajo una condición concreta y reproducible no se
admite*.

## 7. Autoaprobación del agente

**Síntoma.** El mismo agente escribe código, edita tests de aceptación y aprueba
el PR.

**Consecuencia.** Verde falso y riesgo no detectado.

**Corrección.** Separación de roles y revisión independiente (`INV-05`). El
validador (`rsdd_check.py`), `evidence build` y `rsdd conformance` rechazan
expedientes donde `Responsable` y `Revisor` sean idénticos.

## 8. Rellenar huecos de producto

**Síntoma.** El agente inventa un comportamiento "razonable" no especificado.

**Consecuencia.** Producto no deseado y deuda oculta.

**Corrección.** `NEEDS_CONTEXT` y pregunta concreta. El humano decide.

## 9. Cambios zombis

**Síntoma.** Cambios en `/changes` durante semanas sin actividad.

**Consecuencia.** Estado confuso, merges conflictivos, pérdida de contexto.

**Corrección.** Cerrar o marcar `ABANDONED` con motivo y archivar.

## 10. Hablar de features, no de outcomes

**Síntoma.** `PROJECT.md` y PRD llenos de funcionalidades sin resultado esperado.

**Consecuencia.** Se construye lo pedido, no lo necesario.

**Corrección.** Objetivos medibles (`OUT-nn`) y criterio de éxito.

## 11. Copiar Nivel 3 a un proyecto de fin de semana

**Síntoma.** PRD, arquitectura y ROADMAP para una landing desechable.

**Consecuencia.** Se tarda más en documentar que en construir; el método queda
desacreditado.

**Corrección.** Nivel 0–1 y decisión explícita al final.

## 12. Spec y docs en contradicción

**Síntoma.** La spec dice una cosa y el manual otra.

**Consecuencia.** Nadie sabe cuál es la verdad.

**Corrección.** `/spec` es normativo; `/docs` explica. Todo cambio de
comportamiento actualiza ambas capas en el mismo PR.

## 13. Puertas deterministas decorativas

**Síntoma.** CI en rojo, puertas declaradas sin comando verificable o mergeado
"porque es urgente".

**Consecuencia.** Las puertas dejan de proteger y el equipo pierde confianza.

**Corrección.** Si una puerta no puede cumplirse, se documenta la excepción y se
corrige en un plazo. En Nivel 2+, cada fila de `Puertas deterministas` en
`evidence.md` exige comando ejecutable y resultado sin fallo (`rsdd_check.py`,
`close-check`, `conformance`).

## 14. Revisión contra preferencias

**Síntoma.** El revisor pide cambios de estilo sin relación con la spec.

**Consecuencia.** Ruido, retrasos y decisiones arbitrarias.

**Corrección.** La revisión audita contra spec, deltas y constitución. El estilo
lo resuelve el linter.

## 15. Dependencia de una herramienta

**Síntoma.** El método solo funciona con una CLI, un proveedor de IA o un
servicio concreto.

**Consecuencia.** Lock-in y fragilidad.

**Corrección.** Markdown puro, scripts con biblioteca estándar, contratos
agnósticos.

## 16. No reescalar

**Síntoma.** Un cambio Nivel 1 descubre una migración de datos y sigue como si
nada.

**Consecuencia.** Riesgo no gestionado.

**Corrección.** Detente, reescala, actualiza la propuesta y pide aprobación.

## 17. Medir por volumen de documentación

**Síntoma.** Se premia el número de páginas o de artefactos.

**Consecuencia.** Se escribe para lucir, no para reducir riesgo.

**Corrección.** Mide resultados: regresiones, tiempo de retrabajo, cambios
cerrados a tiempo, claridad de las specs.

## 18. El agente como oráculo

**Síntoma.** Se acepta todo lo que dice el agente sin verificar.

**Consecuencia.** Errores plausibles y difíciles de detectar.

**Corrección.** Puertas deterministas + revisión humana de lo irreversible.

## 19. Deriva de spec durante la implementación

**Síntoma.** Durante la fase de código (`BUILD`), el implementador edita
`spec/specs/` o `proposal.md`/`design.md`/deltas aprobados para ajustar la spec
a lo que terminó programando.

**Consecuencia.** Verde falso y pérdida silenciosa del contrato aprobado.

**Corrección.** Si cambia el alcance o un requisito, detente, reescala y pide
nueva aprobación antes de tocar código. Verificado determinísticamente con
`rsdd review check-scope <id>` (`SPEC-DRIFT-DURING-BUILD`).

---

## Señales de que R-SDD está funcionando

- Las preguntas abiertas se resuelven antes de codificar.
- Los PR llegan con criterios y verificación.
- Las specs vivas se actualizan al cerrar.
- Los cambios pequeños no arrastran ceremonia.
- Los agentes se bloquean cuando deben, en lugar de inventar.
- Las regresiones bajan porque los escenarios se convierten en tests.

Si no ves estas señales, revisa qué antipatrón se está colando.
