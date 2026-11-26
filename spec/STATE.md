# STATE — Estado actual de R-SDD

Última actualización: 2026-11-26 19:00 por [agente de evolución]
Última sincronización de specs: 2026-11-26 (001-evidencia-ejecutable)
Modo de trabajo: Secuencial
Fase actual (ROADMAP): N/A — evolución `v0.2.0`

## 1. Cambios activos

| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |
|---|---|---|---|---|---|
| — | — | — | — | — | Ninguno |

No hay cambios activos. Los cambios `000-fundacion-rsdd` y
`001-evidencia-ejecutable` están archivados.

## 2. Última acción relevante

- 2026-11-26: fundación de R-SDD como metodología y especificación normativa.
  Creados `/spec`, `/docs`, `/templates`, `/examples/minimal`, `/scripts`, ADRs
  de fundación y validador determinista.
- 2026-11-26: cambio `001-evidencia-ejecutable` cerrado; specs, plantillas,
  docs, validador y ejemplo actualizados a `0.2.0`.

## 3. Siguiente acción prevista

- Validar el método con un proyecto real y registrar aprendizajes.
- Evaluar la adopción en Speklay y recoger fricción de la evidencia ejecutable.
- Decidir licencia.
- Planificar la traducción al inglés.
- Evaluar si hace falta una CLI `rsdd` o basta con los scripts actuales.

## 4. Bloqueos abiertos (BLOCKED)

- Ninguno.

## 5. Preguntas pendientes para humanos (NEEDS_CONTEXT)

- [P01] Contexto: la licencia no está decidida.
  Pregunta: ¿qué licencia debe adoptar R-SDD?
  Opciones: (A) MIT — permisiva y simple / (B) Apache-2.0 — permisiva con
  cláusula de patentes / (C) CC BY-SA 4.0 — documentación abierta con
  compartir-igual. Recomendación: (A) MIT por simplicidad y adopción, salvo que
  se quiera protección explícita de patentes.

- [P02] Contexto: la traducción al inglés está pendiente.
  Pregunta: ¿se prioriza ahora o tras validar con un proyecto real?
  Opciones: (A) Tras validación / (B) Ahora. Recomendación: (A), para no
  traducir una versión que va a cambiar.

## 6. Deuda o avisos recientes (DONE_WITH_CONCERNS / hotfixes pendientes)

- Licencia pendiente de decisión (P01).
- Traducción al inglés pendiente (P02).
- El validador cubre la estructura mínima; no valida enlaces, semántica de la
  evidencia ni calidad de la revisión.
