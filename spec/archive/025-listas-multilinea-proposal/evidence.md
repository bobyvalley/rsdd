<!-- R-SDD · evidence.md · Nivel: 2 · 025-listas-multilinea-proposal -->

# EVIDENCE — 025-listas-multilinea-proposal (v1.14.1)

## 1. Identidad del cambio

- Cambio: `025-listas-multilinea-proposal`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion`.
- Referencia de spec: `spec/changes/025-listas-multilinea-proposal/specs/verificacion/spec.md`.
- Responsable: Agente Implementador (v1.14.1).
- Fecha de cierre: `2026-12-29`.

## 2. Candidato congelado

- Base: `10da3f5` (`main`, `v1.14.0`).
- Cabeza revisada: working tree congelado sobre `10da3f5`.
- Hash del diff: `sha256:5fbd7edad8dc251635a54fb8cef08d00e39ab00cfca74743dbca355ce8a94b14 (working-tree over 10da3f5)`.
- Referencia de spec: `spec/changes/025-listas-multilinea-proposal/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests `packs/toolkit/cli/` (incl. smoke wheel 1.14.1) | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` | OK (`exit=0`, 82/82) |
| Tests `scripts/` | `python -m unittest discover -s scripts -p "test_*.py"` | OK (`exit=0`, 24/24) |
| Tests `contracts/conformance/` | `python -m unittest discover -s contracts/conformance -p "test_*.py"` | OK (`exit=0`, 5/5) |
| Tests `examples/todo-api/` | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py"` | OK (`exit=0`, 6/6) |
| Validador R-SDD | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links && python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`, 0 errores, 0 avisos) |
| Lint R-SDD | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`, HIGH=0, MEDIUM=0, LOW=0) |
| Versión CLI y diff limpio | `python packs/toolkit/cli/rsdd.py --version && git diff --check` | OK (`exit=0`, `rsdd 1.14.1`) |
| Control de alcance (`check-scope`) | `python packs/toolkit/cli/rsdd.py review check-scope 025-listas-multilinea-proposal --spec-dir spec --files ...` | OK (`exit=0`, 12 archivo(s) verificados) |
| Inicializador PowerShell (`init-rsdd.ps1`) | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-025" -Profile full -Force && python scripts/rsdd_check.py --spec-dir "$env:TEMP\rsdd-check-025\spec"` | OK (`exit=0`, 0 errores, 1 aviso esperado sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R15 (continuaciones multilínea y 3 campos) | 13 tests unitarios en `packs/toolkit/cli/test_rsdd_engine.py` (casos 1–13) | OK (13/13; antes del fix fallaban `case01`–`case04`, `case11`–`case13`) |
| VER-R15 (E2E `export` y `check_diff_scope`) | `test_export_change_manifest_reads_multiline_scope_and_commands`, `test_check_diff_scope_enforces_multiline_allowed_paths_and_readonly_contracts` | OK (2/2; ambos fallaban antes del fix) |
| VER-R15 (documentación y versión `1.14.1`) | `contracts/change-manifest.v1.md`, `docs/05-verificacion.md`, `docs/06-agentes.md`, `rsdd --version` y `rsdd_check.py --strict --check-links` | OK (`rsdd 1.14.1`, `exit=0`, 0 errores, 0 avisos) |

## 5. Revisión independiente

- Revisor: Revisor Independiente R-SDD Capa 3 (`subagent:6eae925b-f02a-4526-8d61-0b8d1d49e21f`, contexto limpio solo lectura — identidad distinta de Responsable, `INV-05`).
- Alcance: `proposal.md`, `design.md`, delta `specs/verificacion/spec.md`, diff completo (`rsdd_engine.py`, `test_rsdd_engine.py`, contrato, docs, versión) y puertas Capa 1.
- Hallazgos:
  - `[H01]` (`LOW`, `accepted` / preexistente no bloqueante): en `packs/toolkit/cli/rsdd_engine.py:230-238`, la rama `if sub_m:` no comprueba `and not unrestricted` (comportamiento previo a `025`; la rama de continuaciones añadida sí lo comprueba).
  - `[H02]` (`LOW`, `fixed` al archivar en `T06`): `spec/STATE.md` figuraba aún en `DRAFT` antes de ejecutar `rsdd change archive`.
- Resultado: aprobado (`ACCEPT`, `HIGH=0, MEDIUM=0, LOW=2`).

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Normalizar la sangría con `_indent_width(prefix) = len(prefix.expandtabs(4))` en lugar de `len(prefix)` para soportar sangría mixta espacios/tabuladores en el caso 12 sin cambiar el enfoque | Bajo | `design.md` §2 | Aceptada |
| D02 | Mantener `templates/proposal.md` intacta y documentar el formato multilínea en `contracts/change-manifest.v1.md`, `docs/05-verificacion.md` y `docs/06-agentes.md` sin alterar `schema_version` (`1.2`) | Bajo | `design.md` §4 | Aceptada |
| D03 | Excluir las menciones previas desfasadas de `README.md`/`README.en.md` (`v1.13.0`) y `STATE.md` (`v1.12.0`) para mantener acotado el parche `v1.14.1` | Bajo | `proposal.md` §6 | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | Solo dominio `verificacion`, motor CLI, tests y docs |
| B. Reversibilidad | 0 | 0 | Cambios acotados en Python y Markdown, 100 % reversibles |
| C. Incertidumbre | 0 | 0 | Solución y 15 tests TDD cerrados y verificados |
| D. Personas | 2 | 2 | Release público de parche `v1.14.1` de `rsdd-cli` |
| E. Exposición | 2 | 2 | Protección `CONTRACT-READONLY` y permisos `allowed_commands` verificados E2E |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (E=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`[VER-R15]`).
- `STATE.md` actualizado: Sí (`rsdd state sync --check`).
- Cambio archivado en: `spec/archive/025-listas-multilinea-proposal`.
- Versión / changelog: `1.14.1`.
