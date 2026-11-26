# STATE — Estado actual de R-SDD

Última actualización: 2026-11-26 16:25 por Roberto Lavalle + agente R-SDD
Última sincronización de specs: 2026-11-26 (002-pulido-v021-y-licencia)
Modo de trabajo: Secuencial
Fase actual (ROADMAP): N/A — evolución `v0.2.1`

## 1. Cambios activos

| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |
|---|---|---|---|---|---|
| — | — | — | — | — | Ninguno |

No hay cambios activos. Los cambios `000-fundacion-rsdd`,
`001-evidencia-ejecutable` y `002-pulido-v021-y-licencia` están archivados.

## 2. Última acción relevante

- 2026-11-26: fundación de R-SDD como metodología y especificación normativa.
  Creados `/spec`, `/docs`, `/templates`, `/examples/minimal`, `/scripts`, ADRs
  de fundación y validador determinista.
- 2026-11-26: cambio `001-evidencia-ejecutable` cerrado; specs, plantillas,
  docs, validador y ejemplo actualizados a `0.2.0`.
- 2026-11-26: cambio `002-pulido-v021-y-licencia` cerrado (`v0.2.1`); licencia
  MIT publicada (`LICENSE`, `ADR-0006`), `ADR-0005` creada, validador
  endurecido con suite `unittest` y CI ampliado.

## 3. Siguiente acción prevista

- Validar el método y la evidencia ejecutable con un proyecto real y registrar
  aprendizajes.
- Planificar la traducción al inglés.
- Evaluar si hace falta una CLI `rsdd` o basta con los scripts actuales.

## 4. Bloqueos abiertos (BLOCKED)

- Ninguno.

## 5. Preguntas pendientes para humanos (NEEDS_CONTEXT)

- [P02] Contexto: la traducción al inglés está pendiente.
  Pregunta: ¿se prioriza ahora o tras validar con un proyecto real?
  Opciones: (A) Tras validación / (B) Ahora. Recomendación: (A), para no
  traducir una versión que va a cambiar.

## 6. Deuda o avisos recientes (DONE_WITH_CONCERNS / hotfixes pendientes)

- Traducción al inglés pendiente (P02).
- El validador cubre la estructura mínima y matriz de aceptación; no valida
  enlaces ni calidad semántica de la revisión.
