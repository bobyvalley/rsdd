#!/usr/bin/env python3
"""Tests unitarios para scripts/rsdd_check.py (solo biblioteca estándar)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import rsdd_check  # noqa: E402


VALID_SPEC = """# SPEC VIVA — Dominio: Auth

Última sincronización: 2026-11-26 (cambio 001-init)

### [AUTH-R01] Inicio de sesión

- Escenario: éxito
  - Given usuario válido
  - When inicia sesión
  - Then accede al sistema

## 3. Invariantes

- [INV-01] Nunca guardar contraseñas en texto plano.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 001-init | 2026-11-26 | Alta inicial |
"""


VALID_PROPOSAL = """# PROPOSAL — [001-demo] Demo

Estado: {status}

| Eje | Puntuación (0/1/2) | Justificación |
|---|---|---|
| A. Alcance | 2 | Varios dominios |
| B. Reversibilidad | 1 | Esfuerzo |
| C. Incertidumbre | 0 | Claro |
| D. Personas | 1 | Equipo |
| E. Exposición | 1 | Usuarios |
| **Total y nivel** | **5 → Nivel 2** | Override: No |

## 7. Preguntas abiertas

{questions}
"""


VALID_TASKS = """# TASKS — [001-demo] Demo

- [x] T01  Implementar
      Cubre: [AUTH-R01]
      Verificación: `python -m unittest`
      Estado: DONE
"""


VALID_EVIDENCE = """# EVIDENCE — [001-demo] Demo

## 1. Identidad del cambio
- Cambio: `001-demo`

## 2. Candidato congelado
- Cabeza revisada: `abc1234`

## 3. Puertas deterministas
| Puerta | Comando | Resultado |
|---|---|---|
| Tests | `python -m unittest` | OK |

## 4. Matriz de aceptación
{matrix}

## 5. Revisión independiente
- Resultado: aprobado

## 6. Decisiones y supuestos
| ID | Supuesto | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Ninguno | Bajo | N/A | Aceptada |

## 7. Riesgo observado
| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Igual |

## 8. Unificación
- `STATE.md` actualizado: 2026-11-26
"""


def write_minimal_repo(
    root: Path,
    *,
    state_text: str | None = None,
    spec_text: str = VALID_SPEC,
) -> Path:
    spec_dir = root / "spec"
    (spec_dir / "specs" / "auth").mkdir(parents=True)
    (spec_dir / "changes").mkdir(parents=True)
    (spec_dir / "archive").mkdir(parents=True)
    (root / "AGENTS.md").write_text("# AGENTS\n", encoding="utf-8")
    (spec_dir / "CONSTITUTION.md").write_text("# CONSTITUTION\n", encoding="utf-8")
    (spec_dir / "PROJECT.md").write_text("# PROJECT\n", encoding="utf-8")
    (spec_dir / "GLOSSARY.md").write_text("# GLOSSARY\n", encoding="utf-8")
    (spec_dir / "STATE.md").write_text(
        state_text
        or "# STATE\n\nÚltima actualización: 2026-11-26\nÚltima sincronización de specs: 2026-11-26 (001-init)\n",
        encoding="utf-8",
    )
    (spec_dir / "specs" / "auth" / "spec.md").write_text(spec_text, encoding="utf-8")
    return spec_dir


def run_check(spec_dir: Path, root: Path) -> rsdd_check.Report:
    report = rsdd_check.Report()
    rsdd_check.check_base(spec_dir, root, report)
    rsdd_check.check_living_specs(spec_dir, report)
    rsdd_check.check_changes(spec_dir, report)
    rsdd_check.check_archive(spec_dir, report)
    return report


class RsddCheckTests(unittest.TestCase):
    def test_repo_spec_strict_passes(self) -> None:
        report = run_check(REPO_ROOT / "spec", REPO_ROOT)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_minimal_example_passes(self) -> None:
        example_root = REPO_ROOT / "examples" / "minimal"
        report = run_check(example_root / "spec", example_root)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_level2_draft_without_evidence_warns_not_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda"),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R02] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (change / "tasks.md").write_text(
                VALID_TASKS + "\n- [x] T02 Cubrir nuevo\n      Cubre: [AUTH-R02]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8"
            )

            report = run_check(spec_dir, root)
            self.assertEqual(report.errors, [])
            self.assertTrue(
                any("evidence.md" in w for w in report.warnings), report.warnings
            )

    def test_level2_approved_without_evidence_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R02] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (change / "tasks.md").write_text(
                VALID_TASKS + "\n- [x] T02 Cubrir nuevo\n      Cubre: [AUTH-R02]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8"
            )

            report = run_check(spec_dir, root)
            self.assertTrue(
                any("sin evidence.md" in e for e in report.errors), report.errors
            )

    def test_evidence_with_empty_acceptance_matrix_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R02] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (change / "tasks.md").write_text(
                VALID_TASKS + "\n- [x] T02 Cubrir nuevo\n      Cubre: [AUTH-R02]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8"
            )
            (change / "evidence.md").write_text(
                VALID_EVIDENCE.format(matrix="Sin tabla todavía."),
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(
                any("Matriz de aceptación" in e for e in report.errors), report.errors
            )

    def test_evidence_valid_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R02] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (change / "tasks.md").write_text(
                VALID_TASKS + "\n- [x] T02 Cubrir nuevo\n      Cubre: [AUTH-R02]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8"
            )
            (change / "evidence.md").write_text(
                VALID_EVIDENCE.format(
                    matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"
                ),
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertEqual(report.errors, [])
            self.assertEqual(report.warnings, [])

    def test_living_spec_missing_sync_date_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bad_spec = VALID_SPEC.replace("2026-11-26 (cambio 001-init)", "sin fecha")
            spec_dir = write_minimal_repo(root, spec_text=bad_spec)

            report = run_check(spec_dir, root)
            self.assertTrue(
                any("Última sincronización" in e for e in report.errors), report.errors
            )

    def test_state_missing_sync_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(
                root, state_text="# STATE\n\nÚltima actualización: 2026-11-26\n"
            )

            report = run_check(spec_dir, root)
            self.assertTrue(
                any("Última sincronización de specs" in e for e in report.errors),
                report.errors,
            )

    def test_approved_proposal_with_open_questions_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(
                    status="APPROVED", questions="- [ ] [Q01] Pregunta abierta"
                ),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R02] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (change / "tasks.md").write_text(
                VALID_TASKS + "\n- [x] T02 Cubrir nuevo\n      Cubre: [AUTH-R02]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8"
            )
            (change / "evidence.md").write_text(
                VALID_EVIDENCE.format(
                    matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"
                ),
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(
                any("preguntas abiertas" in e for e in report.errors), report.errors
            )

    def test_repo_markdown_links_valid(self) -> None:
        report = rsdd_check.Report()
        rsdd_check.check_markdown_links(REPO_ROOT, report)
        self.assertEqual(report.errors, [])

    def test_broken_relative_link_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "Ver [roto](inexistente.md).\n", encoding="utf-8"
            )
            report = rsdd_check.Report()
            rsdd_check.check_markdown_links(root, report)
            self.assertTrue(
                any("Enlace roto" in e for e in report.errors), report.errors
            )

    def test_external_anchor_code_and_placeholder_links_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "\n".join(
                    [
                        "[web](https://example.com)",
                        "[ancla](#seccion)",
                        "[placeholder](<dominio>/spec.md)",
                        "`[inline](no-existe.md)`",
                        "```markdown",
                        "[bloque](tampoco-existe.md)",
                        "```",
                    ]
                ),
                encoding="utf-8",
            )
            report = rsdd_check.Report()
            rsdd_check.check_markdown_links(root, report)
            self.assertEqual(report.errors, [])

    def test_delta_added_duplicate_in_living_spec_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
            (change / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
            (change / "evidence.md").write_text(
                VALID_EVIDENCE.format(matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"),
                encoding="utf-8",
            )
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [AUTH-R01] Duplicado\n- Escenario: x\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(any("ADDED 'AUTH-R01' ya existe" in e for e in report.errors), report.errors)

    def test_delta_modified_or_removed_missing_in_living_spec_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
            (change / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
            (change / "evidence.md").write_text(
                VALID_EVIDENCE.format(matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"),
                encoding="utf-8",
            )
            (change / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## MODIFIED\n### [AUTH-R99] Inexistente\n\n## REMOVED\n- `[AUTH-R98]` Tampoco\n",
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(any("MODIFIED 'AUTH-R99' no existe" in e for e in report.errors), report.errors)
            self.assertTrue(any("REMOVED 'AUTH-R98' no existe" in e for e in report.errors), report.errors)

    def test_tasks_dependency_cycle_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda"),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text("# DELTA\n", encoding="utf-8")
            (change / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
            (change / "tasks.md").write_text(
                "# TASKS\n\n- [ ] T01 Primera\n      Cubre: [AUTH-R01]\n      Verificación: test\n      Dependencias: [T02]\n"
                "- [ ] T02 Segunda\n      Cubre: [AUTH-R01]\n      Verificación: test\n      Dependencias: [T01]\n",
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(any("ciclo detectado" in e for e in report.errors), report.errors)

    def test_tasks_missing_dependency_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            change = spec_dir / "changes" / "001-demo"
            (change / "specs" / "auth").mkdir(parents=True)
            (change / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda"),
                encoding="utf-8",
            )
            (change / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (change / "specs" / "auth" / "spec.md").write_text("# DELTA\n", encoding="utf-8")
            (change / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
            (change / "tasks.md").write_text(
                "# TASKS\n\n- [ ] T01 Primera\n      Cubre: [AUTH-R01]\n      Verificación: test\n      Dependencias: [T99]\n",
                encoding="utf-8",
            )

            report = run_check(spec_dir, root)
            self.assertTrue(any("inexistente 'T99'" in e for e in report.errors), report.errors)

    def test_merged_log_with_placeholders_warns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            arch = spec_dir / "archive" / "001-demo"
            arch.mkdir(parents=True)
            (arch / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: MERGED\n\n- [Tarea TXX] pendiente\n",
                encoding="utf-8",
            )
            report = run_check(spec_dir, root)
            self.assertEqual(report.errors, [])
            self.assertTrue(
                any("placeholders de plantilla" in w for w in report.warnings),
                report.warnings,
            )

    def test_concurrent_active_changes_added_collision_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            for cid in ("001-a", "002-b"):
                ch = spec_dir / "changes" / cid
                (ch / "specs" / "auth").mkdir(parents=True)
                (ch / "proposal.md").write_text(
                    VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda"),
                    encoding="utf-8",
                )
                (ch / "design.md").write_text("# DESIGN\n", encoding="utf-8")
                (ch / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
                (ch / "tasks.md").write_text(
                    "# TASKS\n\n- [ ] T01 Añadir\n      Cubre: [AUTH-R09]\n      Verificación: test\n",
                    encoding="utf-8",
                )
                (ch / "specs" / "auth" / "spec.md").write_text(
                    "# DELTA\n\n## ADDED\n### [AUTH-R09] Nuevo\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                    encoding="utf-8",
                )
            report = run_check(spec_dir, root)
            self.assertTrue(
                any("Colisión concurrente ADDED" in e for e in report.errors),
                report.errors,
            )

    def test_concurrent_active_changes_modified_overlap_warns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            for cid in ("001-a", "002-b"):
                ch = spec_dir / "changes" / cid
                (ch / "specs" / "auth").mkdir(parents=True)
                (ch / "proposal.md").write_text(
                    VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda"),
                    encoding="utf-8",
                )
                (ch / "design.md").write_text("# DESIGN\n", encoding="utf-8")
                (ch / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
                (ch / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
                (ch / "specs" / "auth" / "spec.md").write_text(
                    "# DELTA\n\n## MODIFIED\n### [AUTH-R01] Login\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                    encoding="utf-8",
                )
            report = run_check(spec_dir, root)
            self.assertEqual(report.errors, [], report.errors)
            self.assertTrue(
                any("Solapamiento concurrente" in w for w in report.warnings),
                report.warnings,
            )

    def test_evidence_rejects_gate_without_command_or_failed_when_merged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ev = root / "evidence.md"
            content = (
                VALID_EVIDENCE.format(
                    matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"
                )
                .replace("- Cambio: `001-demo`", "- Cambio: `001-demo`\n- Responsable: agente-dev.")
                .replace("- Resultado: aprobado", "- Revisor: agente-revisor.\n- Resultado: aprobado")
                .replace(
                    "| Tests | `python -m unittest` | OK |",
                    "| Tests | `N/A` | OK |\n| Lint | `ruff check` | FAIL (exit=1) |",
                )
            )
            ev.write_text(content, encoding="utf-8")
            report = rsdd_check.Report()
            rsdd_check.validate_evidence_file(ev, "001/evidence.md", report, check_pending=True)
            self.assertTrue(any("sin comando ejecutable" in e for e in report.errors), report.errors)
            self.assertTrue(any("fallida" in e for e in report.errors), report.errors)

    def test_evidence_rejects_self_review_same_owner_and_reviewer(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ev = root / "evidence.md"
            content = (
                VALID_EVIDENCE.format(
                    matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| AUTH-R01 | `unittest` | OK |"
                )
                .replace("- Cambio: `001-demo`", "- Cambio: `001-demo`\n- Responsable: agente-dev.")
                .replace("- Resultado: aprobado", "- Revisor: `agente-dev`.\n- Resultado: aprobado")
            )
            ev.write_text(content, encoding="utf-8")
            report = rsdd_check.Report()
            rsdd_check.validate_evidence_file(ev, "001/evidence.md", report, check_pending=True)
            self.assertTrue(any("autorrevisión detectada (INV-05)" in e for e in report.errors), report.errors)

    def test_parent_valid_active_change_and_epic_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            (spec_dir / "product" / "epics").mkdir(parents=True)
            (spec_dir / "product" / "epics" / "EP-01.md").write_text("# ÉPICA — [EP-01: Auth]\n", encoding="utf-8")

            p1 = spec_dir / "changes" / "001-parent"
            p1.mkdir(parents=True)
            (p1 / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda")
                .replace("Estado: DRAFT", "Estado: DRAFT\nPadre: EP-01")
                .replace("5 → Nivel 2", "3 → Nivel 1"),
                encoding="utf-8",
            )
            (p1 / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
            (p1 / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")

            c1 = spec_dir / "changes" / "002-child"
            c1.mkdir(parents=True)
            (c1 / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda")
                .replace("Estado: DRAFT", "Estado: DRAFT\nPadre: 001-parent")
                .replace("5 → Nivel 2", "3 → Nivel 1"),
                encoding="utf-8",
            )
            (c1 / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
            (c1 / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")

            report = run_check(spec_dir, root)
            self.assertEqual(report.errors, [], report.errors)

    def test_parent_missing_archived_self_or_cycle_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = write_minimal_repo(root)
            (spec_dir / "archive" / "000-old").mkdir(parents=True)

            cases = [
                ("001-missing", "Padre: 999-nope", "no existe"),
                ("002-archived", "Padre: 000-old", "ya está archivado"),
                ("003-self", "Padre: 003-self", "referenciarse a sí mismo"),
                ("004-cyc-a", "Padre: 005-cyc-b", "ciclo detectado"),
                ("005-cyc-b", "Padre: 004-cyc-a", "ciclo detectado"),
            ]
            for cid, p_line, _ in cases:
                ch = spec_dir / "changes" / cid
                ch.mkdir(parents=True)
                (ch / "proposal.md").write_text(
                    VALID_PROPOSAL.format(status="DRAFT", questions="- [ ] [Q01] Duda")
                    .replace("Estado: DRAFT", f"Estado: DRAFT\n{p_line}")
                    .replace("5 → Nivel 2", "3 → Nivel 1"),
                    encoding="utf-8",
                )
                (ch / "tasks.md").write_text(VALID_TASKS, encoding="utf-8")
                (ch / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")

            report = run_check(spec_dir, root)
            joined = "\n".join(report.errors)
            for _, _, expected_msg in cases:
                self.assertIn(expected_msg, joined)

    def test_greenfield_with_active_added_delta_has_no_missing_living_spec_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = root / "spec"
            (spec_dir / "specs").mkdir(parents=True)
            (spec_dir / "changes").mkdir(parents=True)
            (spec_dir / "archive").mkdir(parents=True)
            (spec_dir / "CONSTITUTION.md").write_text("# CONSTITUTION\n", encoding="utf-8")
            (spec_dir / "PROJECT.md").write_text("# PROJECT\n", encoding="utf-8")
            (spec_dir / "GLOSSARY.md").write_text("# GLOSSARY\n", encoding="utf-8")
            (spec_dir / "STATE.md").write_text(
                "# STATE\nÚltima actualización: 2026-12-19\nÚltima sincronización de specs: 2026-12-19\n",
                encoding="utf-8",
            )
            (root / "AGENTS.md").write_text("# AGENTS\n", encoding="utf-8")

            # Sin cambios activos, debe emitir el WARN original
            report_empty = run_check(spec_dir, root)
            self.assertEqual(report_empty.errors, [])
            self.assertTrue(
                any("No hay specs vivas" in w for w in report_empty.warnings),
                report_empty.warnings,
            )

            # Con un cambio Nivel 2 activo y delta ADDED, no emite WARN
            ch = spec_dir / "changes" / "001-init"
            (ch / "specs" / "platform").mkdir(parents=True)
            (ch / "proposal.md").write_text(
                VALID_PROPOSAL.format(status="APPROVED", questions="Ninguna."),
                encoding="utf-8",
            )
            (ch / "design.md").write_text("# DESIGN\n", encoding="utf-8")
            (ch / "specs" / "platform" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [PLT-R01] Base\n- Escenario: ok\n  - Given a\n  - When b\n  - Then c\n",
                encoding="utf-8",
            )
            (ch / "tasks.md").write_text(
                "- [ ] T01 Base\n      Cubre: [PLT-R01]\n      Verificación: `unittest`\n      Estado: PENDING\n",
                encoding="utf-8",
            )
            (ch / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
            (ch / "evidence.md").write_text(
                VALID_EVIDENCE.format(
                    matrix="| Criterio | Verificación | Evidencia |\n|---|---|---|\n| PLT-R01 | `unittest` | OK |"
                ),
                encoding="utf-8",
            )

            report_gf = run_check(spec_dir, root)
            self.assertEqual(report_gf.errors, [], report_gf.errors)
            self.assertEqual(report_gf.warnings, [], report_gf.warnings)

            # Si ya existe un cambio archivado, NO es greenfield y vuelve a emitir WARN
            (spec_dir / "archive" / "000-prev").mkdir(parents=True)
            report_non_gf = run_check(spec_dir, root)
            self.assertTrue(
                any("No hay specs vivas" in w for w in report_non_gf.warnings),
                report_non_gf.warnings,
            )

    def test_parse_proposal_parent_ignores_ninguno_with_notes_and_keeps_valid_ids(self) -> None:
        self.assertIsNone(
            rsdd_check.parse_proposal_parent("- Padre (opcional): Ninguno (cambio raíz de Fase 4).\n")
        )
        self.assertIsNone(
            rsdd_check.parse_proposal_parent("- Padre (opcional): None (standalone)\n")
        )
        self.assertIsNone(
            rsdd_check.parse_proposal_parent("- Padre (opcional): N/A — independiente\n")
        )
        self.assertEqual(
            rsdd_check.parse_proposal_parent("- Padre (opcional): `008-epic-core` (épica principal).\n"),
            "008-epic-core",
        )
        self.assertEqual(
            rsdd_check.parse_proposal_parent("- Padre (opcional): none-auth\n"),
            "none-auth",
        )

    def test_check_markdown_links_respects_gitignore_outside_and_inside_git(self) -> None:
        import subprocess

        # 1. Directorio sin Git con .gitignore (incluyendo patrón anclado /data/)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".gitignore").write_text("/data/\nignored_doc.md\n", encoding="utf-8")
            (root / "README.md").write_text("Ver [ok](ok.md).\n", encoding="utf-8")
            (root / "ok.md").write_text("# OK\n", encoding="utf-8")
            (root / "data" / "plugins").mkdir(parents=True)
            (root / "data" / "plugins" / "README.md").write_text(
                "Enlace [roto](no-existe.md).\n", encoding="utf-8"
            )
            (root / "ignored_doc.md").write_text(
                "Enlace [roto](tampoco-existe.md).\n", encoding="utf-8"
            )
            (root / "docs" / "data").mkdir(parents=True)
            (root / "docs" / "data" / "not_ignored.md").write_text(
                "Ver [ok](../../ok.md).\n", encoding="utf-8"
            )
            report = rsdd_check.Report()
            rsdd_check.check_markdown_links(root, report)
            self.assertEqual(report.errors, [], report.errors)

            # Verificar que docs/data/not_ignored.md NO es silenciado por /data/
            root_resolved = root.resolve()
            scanned = {
                p.relative_to(root_resolved).as_posix()
                for p in rsdd_check.iter_project_files(root_resolved, suffix=".md")
            }
            self.assertIn("docs/data/not_ignored.md", scanned)
            self.assertNotIn("data/plugins/README.md", scanned)

        # 2. Repositorio Git real con .gitignore
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            (root / ".gitignore").write_text("data/\n", encoding="utf-8")
            (root / "README.md").write_text("Ver [ok](ok.md).\n", encoding="utf-8")
            (root / "ok.md").write_text("# OK\n", encoding="utf-8")
            (root / "data" / "hermes").mkdir(parents=True)
            (root / "data" / "hermes" / "broken.md").write_text(
                "Enlace [roto](inexistente.md).\n", encoding="utf-8"
            )
            report_git = rsdd_check.Report()
            rsdd_check.check_markdown_links(root, report_git)
            self.assertEqual(report_git.errors, [], report_git.errors)

            # Un archivo NO ignorado con enlace roto SÍ se detecta
            (root / "docs").mkdir()
            (root / "docs" / "bad.md").write_text("Ver [roto](falta.md).\n", encoding="utf-8")
            report_bad = rsdd_check.Report()
            rsdd_check.check_markdown_links(root, report_bad)
            self.assertTrue(any("bad.md" in e for e in report_bad.errors), report_bad.errors)


if __name__ == "__main__":
    unittest.main()
