# GLOSSARY — Lenguaje ubicuo de R-SDD

| Término | Definición exacta | Términos a evitar | Dominio |
|---|---|---|---|
| **R-SDD** | Risk-Scaled Spec-Driven Development: metodología de desarrollo guiado por especificaciones con ceremonia proporcional al riesgo. | "Método de niveles" (nombre antiguo), "Spec Kit" (otra cosa) | metodologia |
| **Spec viva** | Documento que describe el comportamiento actual de un dominio. Fuente de verdad. | "Documento de requisitos", "PRD" | artefactos |
| **Cambio** | Unidad de trabajo aislada que describe cómo será el sistema. Vive en `spec/changes/<id>/`. | "Ticket", "feature" | artefactos |
| **Delta** | Bloque `ADDED`, `MODIFIED` o `REMOVED` que modifica una spec viva. | "Parche de spec" | artefactos |
| **Nivel** | Grado de ceremonia (0–3) derivado de la puntuación de riesgo. | "Tamaño", "prioridad" | metodologia |
| **Eje A–E** | Dimensiones de riesgo: alcance, reversibilidad, incertidumbre, personas y exposición. | "Categorías" | metodologia |
| **Override** | Regla que fuerza Nivel 2 mínimo cuando B=2 o E=2. | "Excepción" | metodologia |
| **Reescalado** | Promoción de nivel al detectar un riesgo no previsto durante el cambio. | "Cambio de alcance" | metodologia |
| **Puerta determinista** | Comprobación automática y reproducible que no depende de opinión. | "Check", "test" (no todos los tests son puertas) | verificacion |
| **Capa 1/2/3** | Niveles de verificación: determinista, trazabilidad y revisión independiente. | "Fases de test" | verificacion |
| **Expediente de evidencia** | `evidence.md`: prueba del cierre con candidato, matriz, revisión, riesgo observado y unificación. | "Resumen de tests" | verificacion |
| **Candidato congelado** | Commit, diff o referencia inmutable sobre la que se hace la revisión. | "Última versión" | verificacion |
| **Matriz de aceptación** | Tabla criterio → verificación → evidencia reproducible. | "Lista de tests" | verificacion |
| **Riesgo observado** | Reevaluación A–E con el diff final; solo puede mantener o subir el nivel. | "Riesgo real" | metodologia |
| **Hallazgo de revisión** | Problema con ID, severidad, evidencia y disposición (`fixed`, `accepted`, `rejected`). | "Comentario" | verificacion |
| **Sincronización de spec** | Fecha y cambio que confirman que una spec viva está fusionada y fresca. | "Última edición" | artefactos |
| **DONE** | Tarea completada y verificada contra criterios y puertas. | "Terminado" sin evidencia | agentes |
| **DONE_WITH_CONCERNS** | Completada con deuda, riesgo o supuesto que un humano debe revisar. | "Terminado pero..." | agentes |
| **NEEDS_CONTEXT** | Detenida por falta de información de producto o negocio. | "Bloqueada" (es distinto) | agentes |
| **BLOCKED** | Imposible continuar por dependencia, fallo externo, contradicción o test incompatible. | "Atascada" | agentes |
| **Unificar** | Paso 9: fusionar deltas, archivar el cambio y actualizar `STATE.md`. | "Cerrar el ticket" | metodologia |
| **ADR** | Architecture Decision Record: decisión inmutable con contexto y consecuencias. | "Documento de decisión" | artefactos |
| **Constitución** | Reglas obligatorias y recomendadas del proyecto; bloquea merge si se incumple. | "Guía de estilo" | artefactos |
| **Outcome** | Resultado medible esperado, no una funcionalidad. | "Feature", "requisito" | metodologia |
| **Esqueleto andante** | Primer cambio Nivel 2 de un proyecto: arquitectura base + CI + flujo de punta a punta desplegable. | "MVP" (no es lo mismo) | metodologia |
| **Handoff** | Traspaso de estado entre sesiones o agentes. | "Resumen del chat" | agentes |
| **Hotfix** | Parche de emergencia en producción con reconciliación obligatoria en 24–48 h. | "Arreglo rápido" | verificacion |

## Reglas

- Un término tiene una única definición canónica.
- Si un término cambia de significado, se actualiza aquí y se revisan las specs
  afectadas.
- Los términos a evitar se listan para prohibirlos, no para usarlos.
