<!-- R-SDD · Plantilla: proposal.md · Nivel: 1+ · Obligatoria antes de diseñar -->

# PROPOSAL — 022-ready-check-permisos-y-traza Puerta ready-check, permisos declarativos de sandbox y traza de ejecución

Autor: Roberto Lavalle | Fecha: 2026-12-04 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Cerrar la brecha entre la aprobación de una especificación y el inicio de la implementación mediante una puerta determinista previa al Paso 7 (`rsdd change ready-check`), permitir declarar permisos mínimos de sandbox en `/spec` para runtimes externos (`permissions` en `change-manifest.v1`) y aceptar traza estructurada por tarea (`execution_trace`) en `evidence-input.v1`, codificando además el principio *computar en lugar de predecir*.

## 2. Qué cambia

- Añadir `ready_check` en `rsdd_engine.py` y el subcomando `rsdd change ready-check <id> [--json]` en `rsdd.py` como puerta determinista previa al Paso 7.
- Añadir campos opcionales `Red (opcional)` y `Comandos permitidos (opcional)` en `templates/proposal.md` y exportarlos en `change export` bajo `"permissions"` (top-level, retrocompatible).
- Soportar `"execution_trace"` opcional en `evidence-input.v1` (`validate_evidence_input` y `build_evidence_with_summary`) con sección opcional `## 9. Traza de ejecución` y propagación a `Esquema C`.
- Documentar el principio *computar en lugar de predecir* y las nuevas capacidades en skills, manual y contratos.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Afecta a `packs/toolkit/cli/`, `templates/proposal.md`, `contracts/change-manifest.v1.md`, skills, docs y specs `verificacion` + `agentes` |
| B. Reversibilidad | 1 | Cambios aditivos y retrocompatibles en CLI, plantilla opcional y contrato JSON |
| C. Incertidumbre | 0 | Requisitos, firmas, casos borde y contratos exactos definidos en `plan-v1.12.0.md` |
| D. Personas | 1 | Impacta a usuarios del CLI, skills y runtimes externos (`Runtime-Compliant`) |
| E. Exposición | 1 | Afecta al contrato público `change-manifest.v1` y a una puerta determinista de verificación |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `spec/specs/verificacion/spec.md`, `spec/specs/agentes/spec.md`.
- Padre (opcional): Ninguno.
- Contratos públicos afectados: `contracts/change-manifest.v1.md` (aditivo y retrocompatible), `contracts/runtime-conformance.md` (nota informativa).
- Riesgo global: Medio.
- Reversibilidad: Parcial.
- Rutas permitidas (opcional): `packs/toolkit/**`, `templates/proposal.md`, `contracts/**`, `docs/**`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`, `pyproject.toml`, `spec/**`.
- Contratos de solo lectura (opcional): Ninguno.
- Red (opcional): `none`.
- Comandos permitidos (opcional): `python`, `git`.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Escenario: puerta de preparación previa a implementación (`ready-check`)
  - Given un cambio activo con propuesta incompleta, no aprobada, preguntas abiertas, deltas sin tarea o hallazgo `HIGH`
  - When se ejecuta `rsdd change ready-check <id> [--json]`
  - Then devuelve código `1` indicando los bloqueos; y si está completo y limpio, devuelve código `0`
- [VER-R11] Escenario: exportación de permisos declarativos de sandbox en `change export`
  - Given un `proposal.md` con `Red (opcional)` y `Comandos permitidos (opcional)` (o sin ellos)
  - When se ejecuta `rsdd change export <id>`
  - Then incluye `"permissions": {"network": ..., "allowed_commands": [...]}` manteniendo `scope` retrocompatible
- [VER-R11] Escenario: traza de ejecución por tarea en `evidence-input.v1`
  - Given un JSON de entrada para `evidence build` con `"execution_trace"` válido (incluyendo intentos previos con `exit_code != 0`)
  - When se ejecuta `evidence build`
  - Then valida la estructura, genera `## 9. Traza de ejecución` y propaga `"execution_trace"` al `Esquema C` sin romper `rsdd_check.py`
- [AGT-R04] Escenario: permisos declarativos de sandbox y computación determinista
  - Given un cambio que declara permisos de red/comandos y tareas mecánicas
  - When el implementador ejecuta el Paso 7
  - Then respeta el mínimo privilegio declarado y prioriza herramientas deterministas frente a predicción token a token
- RNF del cambio: `0` dependencias externas Python (`ADR-0004`) y `100%` de retrocompatibilidad con propuestas y `results.json` existentes.

## 6. Fuera de alcance de este cambio

- Orquestador propio de bucles LLM (*Own Your Loops*), reintentos de *self-healing* en vivo sobre `stdout`/`stderr`, carga de contexto por AST o aislamiento OS/contenedores del sandbox (pertenecen al runtime externo).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

Ninguna.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-12-04 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+) o en `log.md` (Nivel 1); el nivel nunca baja.
