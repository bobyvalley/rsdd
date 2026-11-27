# EVIDENCE — [005-studio-ingles-y-multirepo] Studio local opcional, traducción al inglés y guía multi-repo

## 1. Identidad del cambio

- Cambio: `005-studio-ingles-y-multirepo`.
- Nivel declarado: 2.
- Specs afectadas: `artefactos` (`ART-R06`), `verificacion` (`VER-R10`).
- Referencia de spec: deltas fusionados en `spec/specs/artefactos/spec.md` y
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `2157149`.
- Cabeza revisada: working tree tras `T08` y corrección `parents[1]` en `packs/studio/`.
- Hash del diff: reproducible mediante `git diff 2157149`.
- Referencia de spec: `spec/specs/artefactos/spec.md` y
  `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 12 tests en 0.424s |
| Tests unitarios CLI | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 5 tests en 0.626s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 3.070s |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v050" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| STU-R01 (`ART-R06`) | `test_path_traversal_and_archive_write_blocked` y `test_read_and_write_spec_file` | `unittest`: `ok` (HTTP `403` ante `../` y `PUT` en `archive/`; `200` en `STATE.md`) |
| STU-R02 | `test_create_change_via_api_and_close_check`, `test_classify_endpoint_and_override` y `test_static_index_and_status_endpoint` | `unittest`: `ok` (crea cambio Nivel 2 y delega `close-check`) |
| VER-R10 (CI aislado) | `.github/workflows/studio.yml` y `test_studio.py` | Workflow aislado configurado para `packs/studio/**`; 5 tests en verde |
| P02-ING y multi-repo | `rsdd_check.py --spec-dir spec --strict --check-links` | `0 error(es), 0 aviso(s)` en todos los `.md` (`README.en.md`, `docs/en/*`, `contracts/*`) |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `packs/studio/`, `contracts/`, `README.en.md`, `docs/en/`, `spec/`, `.github/` y `README.md`.
- Hallazgos:
  - H01 (HIGH, `STU-R01`): `REPO_ROOT` apuntaba a `parents[2]` en `server.py` y `test_studio.py`. Disposición: `fixed` (corregido a `parents[1]` y verificado con los 5 tests de Studio en verde).
- Resultado: aprobado tras corregir H01.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Studio sin dependencias externas ni base de datos propia | Bajo | `ADR-0008`, `packs/studio/server.py` | Aceptada |
| D02 | Traducción consolidada en `README.en.md` + `docs/en/` (español canónico) | Bajo | `ADR-0002`, `ADR-0008` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Añade `packs/studio/`, `docs/en/`, `README.en.md`, `contracts/` y CI aislado |
| B. Reversibilidad | 1 | 1 | Packs y traducciones opcionales reversibles |
| C. Incertidumbre | 0 | 0 | Alcance definido antes de codificar |
| D. Personas | 2 | 2 | Perfiles técnicos, producto y comunidad internacional |
| E. Exposición | 1 | 1 | Repositorio público; Studio solo en `127.0.0.1` |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/artefactos/spec.md` y `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-27 (`005-studio-ingles-y-multirepo`).
- Cambio archivado en: `spec/archive/005-studio-ingles-y-multirepo/`.
- Versión / changelog: `VERSION` (`0.5.0`) y `CHANGELOG.md` (`## [0.5.0]`).
