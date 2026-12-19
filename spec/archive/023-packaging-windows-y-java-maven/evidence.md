<!-- R-SDD · evidence.md · Nivel 2 · 023-packaging-windows-y-java-maven -->

# EVIDENCE — 023-packaging-windows-y-java-maven Empaquetado portable multi-entorno, `python -m rsdd`, soporte Java/Maven y greenfield

## 1. Identidad del cambio

- Cambio: `023-packaging-windows-y-java-maven`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion`.
- Referencia de spec: `spec/changes/023-packaging-windows-y-java-maven/specs/verificacion/spec.md`.
- Responsable: Agente Implementador (Paso 7).
- Fecha de cierre: 2026-12-19.

## 2. Candidato congelado

- Base: `6c71e2b` (`main`).
- Cabeza revisada: working tree local sobre `6c71e2b` tras aplicar Repair Brief `[H01]`–`[H06]`.
- Hash del diff: se sellará al crear el commit candidato antes del cierre definitivo.
- Referencia de spec: `spec/changes/023-packaging-windows-y-java-maven/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests validador | `python -m unittest discover -s scripts -p "test_*.py"` | OK (`exit=0`, 24/24 tests en 0.727s) |
| Tests CLI y motor (incl. wheel venv y anti-sombreo `scripts/`) | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` | OK (`exit=0`, 62/62 tests en 34.595s) |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py"` | OK (`exit=0`, 5/5 tests en 1.624s) |
| Tests ejemplo todo-api | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py"` | OK (`exit=0`, 6/6 tests en 0.001s) |
| Estructura R-SDD + enlaces | `python scripts/rsdd_check.py --spec-dir spec --root . --strict --check-links` | OK (`exit=0`, 0 errores, 0 avisos) |
| Lint estático R-SDD | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root . --strict` | OK (`exit=0`, HIGH=0, MEDIUM=0, LOW=0) |
| Sincronización STATE | `python packs/toolkit/cli/rsdd.py state sync --spec-dir spec --check` | OK (`exit=0`) |
| Alcance implementación (excl. `spec/STATE.md` sincronizado) | `python packs/toolkit/cli/rsdd.py review check-scope 023-packaging-windows-y-java-maven --spec-dir spec --files pyproject.toml,VERSION,CHANGELOG.md,README.md,README.en.md,rsdd/__init__.py,rsdd/__main__.py,packs/toolkit/cli/rsdd.py,packs/toolkit/cli/rsdd_engine.py,packs/toolkit/cli/test_rsdd_cli.py,packs/toolkit/cli/test_rsdd_engine.py,scripts/rsdd_check.py,scripts/test_rsdd_check.py,.github/workflows/rsdd.yml,spec/changes/023-packaging-windows-y-java-maven/tasks.md,spec/changes/023-packaging-windows-y-java-maven/log.md,spec/changes/023-packaging-windows-y-java-maven/evidence.md` | OK (`exit=0`, 17 archivo(s) verificados) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R13 (wheel + `python -m rsdd` + anti-sombreo CWD `scripts/`) | `test_wheel_install_smoke_in_isolated_venv` en `test_rsdd_cli.py` | OK (`exit=0`, wheel `1.13.0` en `venv` temporal con `smoke_dir/scripts/__init__.py`) |
| VER-R13 (`USER_BASE`, `sysconfig`, `--target` y `importlib.metadata`) | `test_resolve_repo_root_and_version_user_base_fallback`, `test_resolve_repo_root_sysconfig_and_target_layout` y `test_get_version_falls_back_to_importlib_metadata` | OK (`exit=0`) |
| VER-R13 (`lint` `*IT.java`, `*Tests.java`, `@Test` vacío, Java 25/JUnit 5) | `test_lint_quality_scans_java_it_tests_and_empty_at_test_methods` en `test_rsdd_engine.py` | OK (`OrderIT.java` `TEST-TAUTOLOGY`, `EmptyTests.java` `TEST-NO-ASSERTION`, sin falsos positivos con `@DisplayName`, `"""..."""`, `char q = '"'` y `verifyNoInteractions`) |
| VER-R13 (`detect` Maven/ArchUnit/linters) | `test_detect_stack_maven_plugins_and_wrapper_preference` en `test_rsdd_engine.py` | OK (`mvn verify`, `Arquitectura`, `checkstyle`/`spotbugs`/`spotless` y respeto `mvn` vs `./mvnw`) |
| VER-R13 (`check --strict` greenfield y caso negativo `archive/` poblado) | `test_greenfield_with_active_added_delta_has_no_missing_living_spec_warning` en `test_rsdd_check.py` | OK (`0` avisos en greenfield con delta `ADDED`; `WARN` preservado sin cambios o con `archive/` poblado) |

## 5. Revisión independiente

- Revisor: Agente Revisor Independiente — Capa 3 (contexto limpio, solo lectura, identidad distinta de Responsable, `INV-05`).
- Alcance: `proposal.md`, `design.md`, delta `specs/verificacion/spec.md`, `CONSTITUTION.md`, diff completo y pruebas adversariales.
- Hallazgos:
  - [H01] HIGH (`VER-R13`/CI): `setuptools` ausente en Python 3.12 en `.github/workflows/rsdd.yml` con `--no-build-isolation` → `fixed` (instalación explícita de `setuptools` en CI + comprobación `find_spec("setuptools")` en test).
  - [H02] HIGH (`VER-R13`/seguridad CWD): sombreo de `scripts/__init__.py` del CWD al ejecutar `python -m rsdd` → `fixed` (`_import_rsdd_check()` carga `scripts/rsdd_check.py` del paquete instalado vía `importlib.util.spec_from_file_location` + blindado en `test_wheel_install_smoke_in_isolated_venv`).
  - [H03] MEDIUM (`VER-R13`/Java 25): falsos positivos en `_lint_java_empty_tests` con `@DisplayName`, `"""..."""`, `char q = '"'` y `verifyNoInteractions` → `fixed` + 4 casos de regresión en `test_rsdd_engine.py`.
  - [H04] MEDIUM (`VER-R13`/Linux): rutas `sysconfig.get_path("data")` y `local_root/share/rsdd` ausentes en `_candidate_data_roots()` → `fixed` + test unitario.
  - [H05] LOW (`VER-R08`): comando `check-scope` truncado en `evidence.md` y nota sobre `spec/STATE.md` → `fixed`.
  - [H06] LOW (`VER-R13`): caso negativo `spec/archive/` poblado faltante en test greenfield → `fixed`.
- Resultado: aprobado (ACCEPT tras re-verificación independiente de [H01]–[H06]).

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener 0 dependencias externas (`ADR-0004`) usando solo stdlib (`site`, `sysconfig`, `importlib.metadata`, `importlib.util`) | Bajo | `design.md` | Aceptada |
| D02 | `spec/STATE.md` se modifica únicamente por `rsdd state sync` (gestión operativa de índice, no cambios de negocio) | Bajo | `rsdd state sync --check` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Acotado a las rutas permitidas del cambio |
| B. Reversibilidad | 1 | 1 | Cambios retrocompatibles y aditivos |
| C. Incertidumbre | 0 | 0 | Todos los casos borde reproducidos y cubiertos con tests |
| D. Personas | 1 | 1 | Mejora uso multi-Python/JDK en Windows, Linux y CI |
| E. Exposición | 1 | 1 | Paquete `rsdd-cli`, seguridad de importación CWD y puertas deterministas |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`VER-R13`).
- `STATE.md` actualizado: 2026-12-19 (`rsdd change archive` / `rsdd state sync`).
- Cambio archivado en: `spec/archive/023-packaging-windows-y-java-maven`.
- Versión / changelog: `1.13.0` (`VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md`).
