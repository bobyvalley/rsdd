# 00 — Introducción a R-SDD

## 1. El problema

Los equipos que desarrollan software con agentes de IA se enfrentan a una
tensión conocida:

- **El código es cada vez más barato de producir**, pero el contexto, las
  decisiones y los criterios de aceptación siguen siendo caros.
- **Los agentes olvidan entre sesiones** y tienden a rellenar huecos con
  suposiciones plausibles.
- **Los frameworks de especificación existentes** aportan piezas valiosas, pero
  suelen ser o demasiado ligeros (un README y una plantilla) o demasiado
  pesados (ceremonia completa para cualquier cambio).
- **Las specs se desactualizan** en cuanto el código avanza y nadie las fusiona.
- **La revisión se vuelve subjetiva** cuando no hay puertas deterministas que
  separen lo que está roto de lo que "no gusta".

R-SDD nace para resolver esa tensión con una idea simple: **un único formato de
especificación, con niveles de ceremonia proporcionales al riesgo real**.

## 2. Qué es R-SDD

R-SDD (*Risk-Scaled Spec-Driven Development*) es un **modelo operativo de
desarrollo guiado por especificaciones** para equipos humano-agente. Combina:

1. **Un modelo de artefactos**: specs vivas, cambios aislados, deltas, ADRs,
   estado persistente y archivo.
2. **Un mecanismo de escalado por riesgo**: cinco ejes (A–E), una puntuación y
   reglas de override y reescalado.
3. **Un ciclo de vida de nueve pasos** idéntico en todos los niveles, con
   criterios de salida claros.
4. **Un sistema de verificación en tres capas**: puertas deterministas,
   trazabilidad de escenarios y revisión independiente.
5. **Un protocolo de gobierno para agentes**: qué pueden decidir, qué deben
   preguntar, qué tienen prohibido y cómo reportar.
6. **Un kit de plantillas y herramientas** para que el método sea operativo
   desde el primer día.

## 3. Qué no es R-SDD

- **No es un framework de código** ni una librería. No impone lenguaje,
  arquitectura ni herramienta de IA.
- **No es una CLI obligatoria**. Hay scripts de apoyo, pero el método funciona
  con Markdown y un repositorio.
- **No es una metodología ágil completa**. No sustituye a Scrum, Kanban o tu
  proceso de discovery; se integra con ellos.
- **No es "escribir más documentos"**. La ceremonia se activa solo cuando el
  riesgo lo justifica.
- **No es un sustituto del criterio humano**. El humano sigue decidiendo
  producto, prioridades, riesgos aceptados y cierre de cambios.

## 4. Objetivos de diseño

| ID | Objetivo | Cómo se consigue |
|---|---|---|
| G1 | Reducir la ambigüedad antes de codificar | Criterios Given/When/Then y preguntas abiertas a cero |
| G2 | Evitar ceremonia innecesaria | Niveles 0–3 con artefactos activados por riesgo |
| G3 | Mantener el contexto pequeño | Protocolo de arranque que lee solo lo afectado |
| G4 | Hacer el estado recuperable entre sesiones | `STATE.md`, `tasks.md` y `log.md` en el repositorio |
| G5 | Impedir que los agentes hagan trampas | Prohibición de tocar specs/tests de aceptación y revisión independiente |
| G6 | Separar lo objetivo de lo subjetivo | Puertas deterministas antes de la revisión humana |
| G7 | Ser agnóstico y portable | Markdown puro, scripts con biblioteca estándar, sin dependencias |

## 5. No objetivos

- Generar código automáticamente.
- Definir una arquitectura concreta (hexagonal, microservicios, etc.). R-SDD
  exige que la arquitectura esté en la constitución, no impone cuál.
- Reemplazar el control de versiones, el CI o el gestor de incidencias.
- Garantizar que una spec sea "correcta" en términos de producto. Eso es
  responsabilidad humana.

## 6. Los conceptos que debes retener

| Concepto | Definición breve |
|---|---|
| **Spec viva** | Documento que describe el sistema **tal como es hoy**. Fuente de verdad del dominio. |
| **Cambio** | Unidad de trabajo aislada que describe cómo el sistema **va a ser**. Vive en `/spec/changes/<id>/`. |
| **Delta** | Bloque `ADDED`, `MODIFIED` o `REMOVED` que modifica una spec viva. |
| **Nivel** | 0–3. Determina qué artefactos y puertas se activan. |
| **Puerta determinista** | Comprobación automática (compilación, tests, lint, arquitectura, secretos) que no depende de opinión. |
| **Estado de tarea** | `PENDING`, `IN_PROGRESS`, `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`. |
| **Unificar** | Paso 9: fusionar deltas en las specs vivas, archivar el cambio y actualizar `STATE.md`. |

## 7. Cuándo usarlo

**Encaja bien cuando:**

- Trabajas con agentes de IA y necesitas gobierno, no solo prompts.
- Tienes varios dominios, contratos o personas.
- Hay requisitos de seguridad, datos o dinero.
- Quieres que las specs sobrevivan a las sesiones y a las personas.
- Necesitas justificar decisiones y mantener trazabilidad.

**Puede ser excesivo cuando:**

- Es un script desechable de una tarde (usa Nivel 0 y olvídate).
- No hay ningún criterio verificable (investigación exploratoria pura).
- El equipo no puede mantener ni un `STATE.md` mínimo.

En esos casos, R-SDD también dice: **no lo uses todavía**. El método incluye la
opción de no aplicar ceremonia.

## 8. Comparativa resumida

| Enfoque | Pregunta que responde | Lo que R-SDD toma |
|---|---|---|
| SDD | ¿Cómo hago de la spec el centro? | La premisa y el flujo spec-first |
| Spec Kit | ¿Cómo organizo constitución y plantillas? | Constitución, artefactos y comandos como inspiración |
| BMAD | ¿Cómo reparto roles entre agentes? | PRD/arquitectura bajo demanda y roles |
| OpenSpec | ¿Cómo cambio una spec sin romperla? | Deltas sobre specs vivas y cierre |
| PAUL | ¿Cómo sé en qué estado está una tarea? | Estados y escalado |
| GSD | ¿Cómo retomo el trabajo mañana? | Estado persistente |
| ODD | ¿Cuánta ceremonia necesito? | Proporcionalidad al riesgo |

R-SDD no pretende ser "el framework definitivo". Pretende ser **la capa de
método** que hace que las piezas anteriores convivan sin contradicciones.

## 9. Cómo leer esta documentación

1. Empieza por [`01-principios.md`](01-principios.md).
2. Entiende el modelo de artefactos en [`02-modelo-de-artefactos.md`](02-modelo-de-artefactos.md).
3. Aprende a clasificar el riesgo en [`03-escalado-por-riesgo.md`](03-escalado-por-riesgo.md).
4. Sigue el ciclo en [`04-ciclo-de-nueve-pasos.md`](04-ciclo-de-nueve-pasos.md).
5. Aplica las puertas de [`05-verificacion.md`](05-verificacion.md).
6. Si usas agentes, lee [`06-agentes.md`](06-agentes.md).
7. Elige tu escenario en [`07-escenarios.md`](07-escenarios.md).
8. Adopta de forma incremental con [`09-adopcion.md`](09-adopcion.md).

La especificación normativa está en [`/spec`](../spec/). Si hay conflicto entre
este manual y la spec, manda la spec.
