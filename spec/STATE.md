# STATE — Estado actual de R-SDD

Última actualización: 2026-11-26 15:00 por [agente de fundación]
Modo de trabajo: Secuencial
Fase actual (ROADMAP): N/A — fundación `v0.1.0`

## 1. Cambios activos

| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |
|---|---|---|---|---|---|
| — | — | — | — | — | Ninguno |

No hay cambios activos. El cambio fundacional `000-fundacion-rsdd` está
archivado.

## 2. Última acción relevante

- 2026-11-26: fundación de R-SDD como metodología y especificación normativa.
  Creados `/spec`, `/docs`, `/templates`, `/examples/minimal`, `/scripts`, ADRs
  de fundación y validador determinista.

## 3. Siguiente acción prevista

- Validar el método con un proyecto real y registrar aprendizajes.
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
- El validador cubre la estructura mínima; no valida enlaces ni coherencia
  semántica completa.
