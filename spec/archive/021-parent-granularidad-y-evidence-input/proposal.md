<!-- R-SDD — Cambio 021 — Nivel 2 -->

# PROPOSAL — 021-parent-granularidad-y-evidence-input

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-12-03
Aprobado por: Roberto Lavalle (2026-12-03)

## 1. Por qué

Para dar soporte a planificación jerárquica (`epic / parent → mini-cambios`), control determinista de granularidad y un contrato explícito de entrada de evidencia para orquestadores externos sin acoplar R-SDD:

1. **Encadenamiento `parent:`**: campo opcional `Padre:`/`parent:` en `proposal.md`, validado por `rsdd_check.py` (existencia, no archivado, sin ciclos), bloqueo en `close-check` de padres con hijos activos, agrupación en `STATE.md` y exportación en `change export`.
2. **Lint de granularidad**: avisos deterministas en `rsdd lint` (`CHANGE-TOO-MANY-TASKS`, `CHANGE-OVERSIZED-DELTA`) para evitar cambios gigantes (`ART-NF03`).
3. **Contrato `evidence-input.v1`**: versionado `"schema_version": "1.0"` y validación estricta de tipos en Esquema B (`evidence build`).

## 2. Qué cambia

- `scripts/rsdd_check.py`: `parse_proposal_parent` y validación de jerarquía `parent:` en `check_changes`.
- `packs/toolkit/cli/rsdd.py` y `rsdd_engine.py`: `--parent` en `change new`, bloqueo en `close_check`, agrupación en `sync_state`, `"parent"` en `export_change_manifest`, granularidad en `lint_quality` y `validate_evidence_input` en `build_evidence_with_summary`.
- Tests en `scripts/test_rsdd_check.py`, `packs/toolkit/cli/test_rsdd_engine.py` y `test_rsdd_cli.py`.
- `templates/proposal.md`, `contracts/change-manifest.v1.md`, docs ES/EN y release `1.11.0`.

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca validador, CLI/motor, plantilla, contrato y docs |
| B. Reversibilidad | 1 | Aditivo y 100% retrocompatible con `1.x` |
| C. Incertidumbre | 1 | Validación de ciclos y retrocompatibilidad Esquema B |
| D. Personas | 1 | Soporte directo a equipos y orquestadores externos |
| E. Exposición | 1 | Integridad de contrato y jerarquía de cambios |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `artefactos`, `verificacion`.
- Rutas permitidas (opcional): `scripts/`, `packs/toolkit/`, `contracts/change-manifest.v1.md`, `templates/proposal.md`, `docs/`, `spec/`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`, `pyproject.toml`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`.

## 5. Criterios de aceptación

- [AC-01] Given cambios con `Padre:`/`parent:`, When se ejecutan `rsdd_check.py`, `rsdd change new --parent`, `close-check`, `change export` y `state sync`, Then validan existencia/archivado/ciclos, bloquean cierre de padre con hijos activos, agrupan en `STATE.md` y exportan `"parent"`.
- [AC-02] Given un cambio activo con `>15` tareas o delta con `>8` requisitos / `>3` dominios, When se ejecuta `rsdd lint`, Then reporta `CHANGE-TOO-MANY-TASKS` (`MEDIUM`) o `CHANGE-OVERSIZED-DELTA` (`LOW`).
- [AC-03] Given una entrada JSON de `evidence build`, When se ejecuta `validate_evidence_input`, Then acepta `schema_version` `"1.0"`/`"evidence-input.v1"` (o ausente por compatibilidad) y rechaza versiones no soportadas o tipos inválidos con `ValueError`.
- [AC-04] Given `templates/proposal.md`, `contracts/change-manifest.v1.md`, docs ES/EN y `1.11.0`, When se revisan, Then están actualizados y coherentes.
- [AC-05] Given el repositorio completo en `1.11.0`, When se ejecutan todas las puertas deterministas y las 5 suites `unittest`, Then pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Acoplar R-SDD a SQLite, memoria de sesiones o runtimes concretos.

## 7. Preguntas abiertas

Ninguna.
