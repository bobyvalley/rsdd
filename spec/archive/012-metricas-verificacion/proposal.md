# PROPOSAL — [012-metricas-verificacion] Métricas ejecutables de verificación (VER-R07)

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

`VER-R07` define métricas útiles para detectar problemas reales en un proyecto
R-SDD (cambios demasiado grandes, escenarios sin prueba, tasa de reescalado,
distribución de hallazgos y deuda abierta), pero hasta `v1.1.0` no existía un
comando determinista que las calculara automáticamente desde `/spec`.

## 2. Qué cambia

- Nuevas funciones `compute_metrics(spec_dir)` y `format_metrics_markdown(metrics)`
  en `packs/toolkit/cli/rsdd_engine.py` (solo lectura sobre `/spec`, cero
  dependencias externas).
- Nuevo subcomando `rsdd metrics [--spec-dir spec] [--json] [--out reporte.md]`
  en `packs/toolkit/cli/rsdd.py`.
- Actualización de `VER-R07` en `spec/specs/verificacion/spec.md`,
  `docs/05-verificacion.md`, `packs/toolkit/README.md` y `spec/ROADMAP.md`
  (Fase 7 `DONE`).
- Nuevos tests unitarios en `test_rsdd_engine.py` y `test_rsdd_cli.py`.
- Publicación de `v1.2.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Toca `packs/toolkit/cli/`, `verificacion/spec.md`, `docs/05-verificacion.md` |
| B. Reversibilidad | 1 | Reversible con esfuerzo, comando aditivo de solo lectura |
| C. Incertidumbre | 0 | Métricas ya definidas en `VER-R07` |
| D. Personas | 1 | Equipos y revisores |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **4 → Nivel 2** | Override aplicado: No (elevado a Nivel 2 por política de dogfooding) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: ninguno (comando aditivo de solo lectura).
- Rutas permitidas (opcional):
  - `packs/toolkit/`
  - `spec/`
  - `docs/05-verificacion.md`
  - `pyproject.toml`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`
  - `contracts/change-manifest.v1.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R07] Extracción determinista de métricas de verificación (`rsdd metrics`).
  - Given un repositorio `/spec` con specs vivas, cambios activos/archivados y expedientes `evidence.md`
  - When se ejecuta `rsdd metrics --spec-dir spec [--json] [--out reporte.md]`
  - Then calcula tamaño medio/máximo, alertas `>15` tareas (`ART-NF03`), tasa de reescalado, cobertura de matriz/verificación, hallazgos (`fixed`/`accepted`/`rejected`) y deuda abierta sin modificar `/spec`
- RNF: cero dependencias externas (`ADR-0004`) y operación de solo lectura sobre `/spec`.

## 6. Fuera de alcance de este cambio

- Ejemplo ejecutable con código y tests reales, PyPI, `docs/en/` completo y
  adaptadores IDE (reservados para `v1.3.0`, Fase 8).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿`rsdd metrics` modifica archivos dentro de `/spec`?
  - Respuesta humana: No, es estrictamente de solo lectura sobre `/spec` (salvo `--out <ruta>` explícito).

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
