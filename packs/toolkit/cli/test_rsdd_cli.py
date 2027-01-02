#!/usr/bin/env python3
"""Tests unitarios para packs/toolkit/cli/rsdd.py (solo biblioteca estándar)."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

CLI_DIR = Path(__file__).resolve().parent
REPO_ROOT = CLI_DIR.parents[2]
if str(CLI_DIR) not in sys.path:
    sys.path.insert(0, str(CLI_DIR))

import rsdd  # noqa: E402


class RsddCliTests(unittest.TestCase):
    def test_classify_levels_and_overrides(self) -> None:
        self.assertEqual(rsdd.classify_risk(0, 0, 0, 0, 0)["level"], 0)
        self.assertEqual(rsdd.classify_risk(1, 1, 0, 0, 1)["level"], 1)
        self.assertEqual(rsdd.classify_risk(2, 1, 1, 1, 1)["level"], 2)

        b_override = rsdd.classify_risk(0, 2, 0, 0, 0)
        self.assertEqual(b_override["level"], 2)
        self.assertTrue(b_override["override"])

        e_override = rsdd.classify_risk(0, 0, 0, 0, 2)
        self.assertEqual(e_override["level"], 2)
        self.assertTrue(e_override["override"])

        self.assertEqual(rsdd.classify_risk(2, 2, 2, 1, 1)["level"], 3)

        with self.assertRaises(ValueError):
            rsdd.classify_risk(3, 0, 0, 0, 0)

    def test_init_full_with_delivery_pack_and_clean_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = rsdd.main(
                    ["init", "--target", str(target), "--profile", "full", "--pack", "delivery"]
                )
            self.assertEqual(rc, 0)
            self.assertTrue((target / "spec" / "CONSTITUTION.md").is_file())
            self.assertTrue((target / "spec" / "ROADMAP.md").is_file())
            self.assertTrue((target / "spec" / "product" / "brief.md").is_file())
            self.assertTrue((target / "spec" / "product" / "prd.md").is_file())
            self.assertTrue((target / "spec" / "architecture" / "vision.md").is_file())

            with redirect_stdout(io.StringIO()):
                check_rc = rsdd.main(
                    ["check", "--spec-dir", str(target / "spec"), "--root", str(target)]
                )
            self.assertEqual(check_rc, 0)

    def test_change_new_autonumbering_and_level2_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(target), "--profile", "standard"])
            spec_dir = target / "spec"

            with redirect_stdout(io.StringIO()):
                rc1 = rsdd.main(
                    ["change", "new", "primero", "--level", "1", "--spec-dir", str(spec_dir)]
                )
            self.assertEqual(rc1, 0)
            c1 = spec_dir / "changes" / "001-primero"
            self.assertTrue((c1 / "proposal.md").is_file())
            self.assertTrue((c1 / "tasks.md").is_file())
            self.assertTrue((c1 / "log.md").is_file())
            self.assertFalse((c1 / "design.md").exists())
            self.assertFalse((c1 / "evidence.md").exists())

            with redirect_stdout(io.StringIO()):
                rc2 = rsdd.main(
                    [
                        "change",
                        "new",
                        "segundo",
                        "--level",
                        "2",
                        "--domains",
                        "auth,pagos",
                        "--spec-dir",
                        str(spec_dir),
                    ]
                )
            self.assertEqual(rc2, 0)
            c2 = spec_dir / "changes" / "002-segundo"
            self.assertTrue((c2 / "design.md").is_file())
            self.assertTrue((c2 / "evidence.md").is_file())
            self.assertTrue((c2 / "specs" / "auth" / "spec.md").is_file())
            self.assertTrue((c2 / "specs" / "pagos" / "spec.md").is_file())
            self.assertIn("002-segundo", (c2 / "proposal.md").read_text(encoding="utf-8"))

    def test_change_close_check_fails_when_incomplete_and_passes_when_ready(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(target), "--profile", "standard"])
                rsdd.main(
                    [
                        "change",
                        "new",
                        "demo",
                        "--level",
                        "2",
                        "--domains",
                        "auth",
                        "--spec-dir",
                        str(target / "spec"),
                    ]
                )
            spec_dir = target / "spec"
            change_dir = spec_dir / "changes" / "001-demo"

            with redirect_stdout(io.StringIO()):
                fail_rc = rsdd.main(
                    ["change", "close-check", "001-demo", "--spec-dir", str(spec_dir)]
                )
            self.assertEqual(fail_rc, 1)

            (change_dir / "proposal.md").write_text(
                "# PROPOSAL — 001-demo\nEstado: APPROVED\n"
                "| **Total y nivel** | **5 → Nivel 2** |\n"
                "## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            (change_dir / "tasks.md").write_text(
                "# TASKS — 001-demo\n\n- [x] T01  Implementar\n"
                "      Cubre: [AUTH-R01]\n      Verificación: `unittest`\n      Estado: DONE\n",
                encoding="utf-8",
            )
            (change_dir / "evidence.md").write_text(
                "\n".join(
                    [
                        "# EVIDENCE — 001-demo",
                        "## 1. Identidad del cambio",
                        "- Cambio: `001-demo`",
                        "## 2. Candidato congelado",
                        "- Cabeza revisada: `abc1234`",
                        "## 3. Puertas deterministas",
                        "| Puerta | Comando | Resultado |",
                        "|---|---|---|",
                        "| Tests | `python -m unittest` | OK |",
                        "## 4. Matriz de aceptación",
                        "| Criterio | Verificación | Evidencia |",
                        "|---|---|---|",
                        "| AUTH-R01 | `unittest` | OK |",
                        "## 5. Revisión independiente",
                        "- Revisor: revisor-independiente.",
                        "- Resultado: aprobado",
                        "## 6. Decisiones y supuestos",
                        "| ID | Supuesto | Riesgo | Evidencia | Disposición |",
                        "|---|---|---|---|---|",
                        "| D01 | Ninguno | Bajo | N/A | Aceptada |",
                        "## 7. Riesgo observado",
                        "| Eje | Declarado | Observado | Justificación |",
                        "|---|---|---:|---|",
                        "| A. Alcance | 1 | 1 | Igual |",
                        "## 8. Unificación",
                        "- `STATE.md` actualizado: 2026-11-27",
                    ]
                ),
                encoding="utf-8",
            )

            with redirect_stdout(io.StringIO()):
                ok_rc = rsdd.main(
                    ["change", "close-check", "001-demo", "--spec-dir", str(spec_dir)]
                )
            self.assertEqual(ok_rc, 0)

    def test_check_and_status_on_repo(self) -> None:
        with redirect_stdout(io.StringIO()):
            check_rc = rsdd.main(
                [
                    "check",
                    "--spec-dir",
                    str(REPO_ROOT / "spec"),
                    "--root",
                    str(REPO_ROOT),
                    "--strict",
                    "--check-links",
                ]
            )
        self.assertEqual(check_rc, 0)

        out = io.StringIO()
        with redirect_stdout(out):
            status_rc = rsdd.main(["status", "--spec-dir", str(REPO_ROOT / "spec")])
        self.assertEqual(status_rc, 0)
        self.assertIn("Specs vivas:", out.getvalue())

    def test_version_flag_and_pyproject_zero_dependencies(self) -> None:
        import tomllib

        expected_version = (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        out = io.StringIO()
        with redirect_stdout(out):
            with self.assertRaises(SystemExit) as cm:
                rsdd.main(["--version"])
        self.assertEqual(cm.exception.code, 0)
        self.assertIn(f"rsdd {expected_version}", out.getvalue())

        pyproject = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(pyproject["project"]["version"], expected_version)
        self.assertEqual(pyproject["project"]["dependencies"], [])
        self.assertIn("Repository", pyproject["project"]["urls"])
        self.assertGreater(len(pyproject["project"]["classifiers"]), 0)
        self.assertTrue((REPO_ROOT / ".github" / "workflows" / "publish-pypi.yml").is_file())

    def test_state_sync_cli_check_and_fix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(target), "--profile", "standard"])
                rsdd.main(["change", "new", "primero", "--level", "2", "--domains", "auth", "--spec-dir", str(target / "spec")])
            spec_dir = target / "spec"

            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc_stale = rsdd.main(["state", "sync", "--spec-dir", str(spec_dir), "--check"])
            self.assertEqual(rc_stale, 1)

            with redirect_stdout(io.StringIO()):
                rc_sync = rsdd.main(["state", "sync", "--spec-dir", str(spec_dir)])
            self.assertEqual(rc_sync, 0)

            with redirect_stdout(io.StringIO()):
                rc_ok = rsdd.main(["state", "sync", "--spec-dir", str(spec_dir), "--check"])
            self.assertEqual(rc_ok, 0)
            self.assertIn("001-primero", (spec_dir / "STATE.md").read_text(encoding="utf-8"))

    def test_metrics_cli_markdown_json_and_out_file(self) -> None:
        import json

        out_md = io.StringIO()
        with redirect_stdout(out_md):
            rc_md = rsdd.main(["metrics", "--spec-dir", str(REPO_ROOT / "spec")])
        self.assertEqual(rc_md, 0)
        self.assertIn("# Métricas de verificación R-SDD", out_md.getvalue())

        out_json = io.StringIO()
        with redirect_stdout(out_json):
            rc_json = rsdd.main(["metrics", "--spec-dir", str(REPO_ROOT / "spec"), "--json"])
        self.assertEqual(rc_json, 0)
        parsed = json.loads(out_json.getvalue())
        self.assertEqual(parsed["metrics_version"], "1.0")

        with tempfile.TemporaryDirectory() as tmp:
            report_path = Path(tmp) / "reporte.md"
            with redirect_stdout(io.StringIO()):
                rc_out = rsdd.main(["metrics", "--spec-dir", str(REPO_ROOT / "spec"), "--out", str(report_path)])
            self.assertEqual(rc_out, 0)
            self.assertTrue(report_path.is_file())
            self.assertIn("# Métricas de verificación R-SDD", report_path.read_text(encoding="utf-8"))

    def test_init_with_ide_adapters_and_no_overwrite_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rc1 = rsdd.main(
                    [
                        "init",
                        "--target",
                        str(target),
                        "--profile",
                        "standard",
                        "--adapter",
                        "claude",
                        "--adapter",
                        "cursor",
                    ]
                )
            self.assertEqual(rc1, 0)
            claude_file = target / "CLAUDE.md"
            cursor_file = target / ".cursor" / "rules" / "rsdd.mdc"
            copilot_file = target / ".github" / "copilot-instructions.md"
            skill_file = target / ".agent" / "skills" / "rsdd" / "SKILL.md"
            self.assertTrue(claude_file.is_file())
            self.assertTrue(cursor_file.is_file())
            self.assertFalse(copilot_file.exists())

            claude_file.write_text("# CUSTOM CLAUDE\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                rc2 = rsdd.main(["init", "--target", str(target), "--profile", "standard", "--adapter", "all"])
            self.assertEqual(rc2, 0)
            self.assertTrue(copilot_file.is_file())
            self.assertTrue(skill_file.is_file())
            self.assertEqual(claude_file.read_text(encoding="utf-8"), "# CUSTOM CLAUDE\n")

            with redirect_stdout(io.StringIO()):
                rc3 = rsdd.main(["init", "--target", str(target), "--profile", "standard", "--adapter", "claude", "--force"])
            self.assertEqual(rc3, 0)
            self.assertIn("Follow the canonical R-SDD protocol", claude_file.read_text(encoding="utf-8"))

    def test_init_with_agent_skills_adapters_and_no_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rc1 = rsdd.main(
                    [
                        "init",
                        "--target",
                        str(target),
                        "--profile",
                        "standard",
                        "--adapter",
                        "agents-skills",
                        "--adapter",
                        "claude-skills",
                    ]
                )
            self.assertEqual(rc1, 0)
            skills = ("rsdd-bootstrap", "rsdd-propose", "rsdd-implement", "rsdd-review", "rsdd-close")
            for sk in skills:
                ag_file = target / ".agents" / "skills" / sk / "SKILL.md"
                cl_file = target / ".claude" / "skills" / sk / "SKILL.md"
                self.assertTrue(ag_file.is_file(), ag_file)
                self.assertTrue(cl_file.is_file(), cl_file)
                self.assertIn(f"name: {sk}", ag_file.read_text(encoding="utf-8"))
            impl_text = (target / ".agents" / "skills" / "rsdd-implement" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("Implementation Repair Brief", impl_text)
            self.assertIn("SPEC-DRIFT-DURING-BUILD", impl_text)

            custom_review = target / ".agents" / "skills" / "rsdd-review" / "SKILL.md"
            custom_review.write_text("# CUSTOM SKILL\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                rc2 = rsdd.main(["init", "--target", str(target), "--profile", "standard", "--adapter", "all"])
            self.assertEqual(rc2, 0)
            self.assertEqual(custom_review.read_text(encoding="utf-8"), "# CUSTOM SKILL\n")
            self.assertTrue((target / "CLAUDE.md").is_file())

            with redirect_stdout(io.StringIO()):
                rc3 = rsdd.main(
                    ["init", "--target", str(target), "--profile", "standard", "--adapter", "agents-skills", "--force"]
                )
            self.assertEqual(rc3, 0)
            self.assertIn("name: rsdd-review", custom_review.read_text(encoding="utf-8"))

    def test_lint_and_review_cli_commands(self) -> None:
        import json

        out_lint = io.StringIO()
        with redirect_stdout(out_lint):
            rc_lint = rsdd.main(["lint", "--spec-dir", str(REPO_ROOT / "spec"), "--root", str(REPO_ROOT), "--json"])
        self.assertEqual(rc_lint, 0)
        lint_data = json.loads(out_lint.getvalue())
        self.assertEqual(lint_data["summary"]["high"], 0)

        out_scope = io.StringIO()
        with redirect_stdout(out_scope):
            rc_scope = rsdd.main(
                [
                    "review",
                    "check-scope",
                    "014-calidad-semantica-y-revision",
                    "--spec-dir",
                    str(REPO_ROOT / "spec"),
                    "--files",
                    "packs/toolkit/cli/rsdd.py",
                ]
            )
        self.assertEqual(rc_scope, 0)

        out_drift = io.StringIO()
        with redirect_stdout(out_drift):
            rc_drift = rsdd.main(
                [
                    "review",
                    "check-scope",
                    "014-calidad-semantica-y-revision",
                    "--spec-dir",
                    str(REPO_ROOT / "spec"),
                    "--files",
                    "spec/specs/verificacion/spec.md",
                    "--json",
                ]
            )
        self.assertEqual(rc_drift, 1)
        drift_data = json.loads(out_drift.getvalue())
        self.assertEqual(drift_data["violations"][0]["code"], "SPEC-DRIFT-DURING-BUILD")

        with redirect_stdout(io.StringIO()):
            rc_drift_ok = rsdd.main(
                [
                    "review",
                    "check-scope",
                    "014-calidad-semantica-y-revision",
                    "--spec-dir",
                    str(REPO_ROOT / "spec"),
                    "--files",
                    "spec/specs/verificacion/spec.md",
                    "--allow-spec-drift",
                ]
            )
        self.assertEqual(rc_drift_ok, 0)

        with tempfile.TemporaryDirectory() as tmp:
            pack_path = Path(tmp) / "review-pack.md"
            with redirect_stdout(io.StringIO()):
                rc_pack = rsdd.main(
                    [
                        "review",
                        "pack",
                        "014-calidad-semantica-y-revision",
                        "--spec-dir",
                        str(REPO_ROOT / "spec"),
                        "--out",
                        str(pack_path),
                    ]
                )
            self.assertEqual(rc_pack, 0)
            self.assertTrue(pack_path.is_file())
            self.assertIn("REVIEW PACK", pack_path.read_text(encoding="utf-8"))

    def test_todo_api_example_is_runtime_compliant_and_lint_clean(self) -> None:
        todo_root = REPO_ROOT / "examples" / "todo-api"
        todo_spec = todo_root / "spec"
        with redirect_stdout(io.StringIO()):
            rc_chk = rsdd.main(
                [
                    "check",
                    "--spec-dir",
                    str(todo_spec),
                    "--root",
                    str(todo_root),
                    "--strict",
                    "--check-links",
                ]
            )
            rc_sync = rsdd.main(["state", "sync", "--spec-dir", str(todo_spec), "--check"])
            rc_conf = rsdd.main(
                [
                    "conformance",
                    "--spec-dir",
                    str(todo_spec),
                    "--root",
                    str(todo_root),
                    "--change",
                    "001-gestion-tareas",
                ]
            )
            rc_lint = rsdd.main(["lint", "--spec-dir", str(todo_spec), "--root", str(todo_root), "--strict"])
        self.assertEqual(rc_chk, 0)
        self.assertEqual(rc_sync, 0)
        self.assertEqual(rc_conf, 0)
        self.assertEqual(rc_lint, 0)

    def test_detect_cli_and_lint_baseline_exit_codes(self) -> None:
        import json

        out_det = io.StringIO()
        with redirect_stdout(out_det):
            rc_det = rsdd.main(["detect", "--root", str(REPO_ROOT), "--json"])
        self.assertEqual(rc_det, 0)
        det_data = json.loads(out_det.getvalue())
        self.assertIn("python", det_data["stacks"])
        self.assertIn("github-actions", det_data["ci"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = root / "spec"
            (spec_dir / "specs" / "core").mkdir(parents=True)
            (spec_dir / "specs" / "core" / "spec.md").write_text(
                "# SPEC VIVA — Dominio: Core\n\n### [CORE-R01] Regla\n\n- Escenario: ok\n  - Given entrada\n  - When procesa\n  - Then responde HTTP 200\n",
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / "tests" / "test_demo.py").write_text(
                "def test_taut():\n    assert True\n", encoding="utf-8"
            )
            missing_base = spec_dir / "missing-baseline.json"
            with redirect_stderr(io.StringIO()):
                rc_missing = rsdd.main(
                    ["lint", "--spec-dir", str(spec_dir), "--root", str(root), "--baseline", str(missing_base)]
                )
            self.assertEqual(rc_missing, 2)

            baseline_file = spec_dir / "lint-baseline.json"
            with redirect_stdout(io.StringIO()):
                rc_upd = rsdd.main(
                    ["lint", "--spec-dir", str(spec_dir), "--root", str(root), "--update-baseline", str(baseline_file)]
                )
                rc_base = rsdd.main(
                    ["lint", "--spec-dir", str(spec_dir), "--root", str(root), "--baseline", str(baseline_file)]
                )
            self.assertEqual(rc_upd, 0)
            self.assertEqual(rc_base, 0)

    def test_metrics_cli_max_wip_option(self) -> None:
        import json

        out_m = io.StringIO()
        with redirect_stdout(out_m):
            rc_m = rsdd.main(["metrics", "--spec-dir", str(REPO_ROOT / "spec"), "--max-wip", "2", "--json"])
        self.assertEqual(rc_m, 0)
        data = json.loads(out_m.getvalue())
        self.assertEqual(data["changes"]["max_wip"], 2)

    def test_change_new_with_parent_option_writes_padre_field(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = Path(tmp) / "spec"
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", tmp, "--profile", "standard"])
                rc_p = rsdd.main(["change", "new", "epic-auth", "--level", "2", "--domains", "auth", "--spec-dir", str(spec_dir)])
                rc_c = rsdd.main(
                    [
                        "change",
                        "new",
                        "login-part",
                        "--level",
                        "1",
                        "--domains",
                        "auth",
                        "--parent",
                        "001-epic-auth",
                        "--spec-dir",
                        str(spec_dir),
                    ]
                )
            self.assertEqual(rc_p, 0)
            self.assertEqual(rc_c, 0)
            child_prop = (spec_dir / "changes" / "002-login-part" / "proposal.md").read_text(encoding="utf-8")
            self.assertIn("Padre: 001-epic-auth", child_prop)

    def test_change_ready_check_cli_text_and_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = root / "spec"
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(root), "--profile", "standard"])
                rsdd.main(["change", "new", "demo", "--level", "2", "--domains", "auth", "--spec-dir", str(spec_dir)])

            out_fail = io.StringIO()
            with redirect_stdout(out_fail):
                rc_fail = rsdd.main(
                    ["change", "ready-check", "001-demo", "--spec-dir", str(spec_dir), "--root", str(root), "--json"]
                )
            self.assertEqual(rc_fail, 1)
            payload_fail = json.loads(out_fail.getvalue())
            self.assertFalse(payload_fail["ready"])
            self.assertGreater(len(payload_fail["errors"]), 0)

            ch = spec_dir / "changes" / "001-demo"
            (ch / "proposal.md").write_text(
                "# PROPOSAL — 001-demo\n\nAutor: dev | Fecha: 2026-12-04 | Estado: APPROVED\n\n"
                "## 1. Por qué\nHabilitar bloqueo por intentos fallidos.\n\n"
                "## 3. Clasificación de nivel (ejes A–E)\n"
                "| Eje | Puntuación (0/1/2) | Justificación breve |\n|---|---|---|\n"
                "| A. Alcance | 1 | Un dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n"
                "| **Total y nivel** | **5 → Nivel 2** | No |\n\n"
                "## 5. Criterios de aceptación\n- [AUTH-R01] Escenario: bloqueo\n"
                "  - Given 4 intentos fallidos\n  - When falla el quinto intento\n  - Then bloquea la cuenta\n\n"
                "## 6. Fuera de alcance\n- Recuperación por SMS.\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            (ch / "design.md").write_text("# DESIGN — 001-demo\n\nDiseño concreto sin placeholders.\n", encoding="utf-8")
            (ch / "specs" / "auth" / "spec.md").write_text(
                "# DELTA SPEC — auth\n\n## ADDED\n\n### [AUTH-R01] Bloqueo temporal\n\n"
                "Descripción: bloquea tras 5 intentos.\n\n"
                "- Escenario: bloqueo\n  - Given 4 intentos fallidos\n  - When falla el quinto intento\n  - Then bloquea la cuenta 15 minutos\n",
                encoding="utf-8",
            )
            (ch / "tasks.md").write_text(
                "# TASKS — 001-demo\n\n- [ ] T01  Implementar bloqueo\n  Cubre: AUTH-R01\n  Verificación: python -m unittest\n  Dependencias: Ninguna\n  Asignable a: dev\n  Estado: PENDING\n",
                encoding="utf-8",
            )

            out_ok = io.StringIO()
            with redirect_stdout(out_ok):
                rc_ok = rsdd.main(
                    ["change", "ready-check", "001-demo", "--spec-dir", str(spec_dir), "--root", str(root)]
                )
            self.assertEqual(rc_ok, 0)
            self.assertIn("listo para Paso 7", out_ok.getvalue())

            out_ok_json = io.StringIO()
            with redirect_stdout(out_ok_json):
                rc_ok_json = rsdd.main(
                    ["change", "ready-check", "001-demo", "--spec-dir", str(spec_dir), "--root", str(root), "--json"]
                )
            self.assertEqual(rc_ok_json, 0)
            payload_ok = json.loads(out_ok_json.getvalue())
            self.assertTrue(payload_ok["ready"])
            self.assertEqual(payload_ok["errors"], [])

    def test_resolve_repo_root_and_version_user_base_fallback(self) -> None:
        from unittest import mock

        with tempfile.TemporaryDirectory() as tmp:
            fake_user_base = Path(tmp) / "userbase"
            fake_share = fake_user_base / "share" / "rsdd"
            (fake_share / "templates").mkdir(parents=True)
            (fake_share / "VERSION").write_text("9.9.9\n", encoding="utf-8")

            fake_cli_dir = Path(tmp) / "site-packages" / "packs" / "toolkit" / "cli"
            fake_cli_dir.mkdir(parents=True)
            fake_prefix = Path(tmp) / "empty-prefix"

            with (
                mock.patch.object(rsdd, "CLI_DIR", fake_cli_dir),
                mock.patch.object(sys, "prefix", str(fake_prefix)),
                mock.patch.object(sys, "base_prefix", str(fake_prefix)),
                mock.patch("site.USER_BASE", str(fake_user_base)),
            ):
                self.assertEqual(rsdd._resolve_repo_root(), fake_share)
                self.assertEqual(rsdd.get_version(), "9.9.9")

    def test_get_version_falls_back_to_importlib_metadata(self) -> None:
        from unittest import mock

        with tempfile.TemporaryDirectory() as tmp:
            fake_cli_dir = Path(tmp) / "site-packages" / "packs" / "toolkit" / "cli"
            fake_cli_dir.mkdir(parents=True)
            fake_prefix = Path(tmp) / "empty-prefix"

            with (
                mock.patch.object(rsdd, "CLI_DIR", fake_cli_dir),
                mock.patch.object(sys, "prefix", str(fake_prefix)),
                mock.patch.object(sys, "base_prefix", str(fake_prefix)),
                mock.patch("site.USER_BASE", str(fake_prefix)),
                mock.patch("importlib.metadata.version", return_value="2.3.4"),
            ):
                self.assertEqual(rsdd.get_version(), "2.3.4")

    def test_import_engine_portable(self) -> None:
        engine = rsdd._import_engine()
        self.assertTrue(hasattr(engine, "lint_quality"))
        self.assertTrue(hasattr(engine, "detect_stack"))
        self.assertEqual(
            Path(engine.__file__).resolve(),
            (rsdd.CLI_DIR / "rsdd_engine.py").resolve(),
        )

    def test_resolve_repo_root_sysconfig_and_target_layout(self) -> None:
        from unittest import mock

        with tempfile.TemporaryDirectory() as tmp:
            fake_data = Path(tmp) / "usr-local"
            fake_share = fake_data / "share" / "rsdd"
            (fake_share / "templates").mkdir(parents=True)
            (fake_share / "VERSION").write_text("8.8.8\n", encoding="utf-8")

            fake_cli_dir = Path(tmp) / "dist-packages" / "packs" / "toolkit" / "cli"
            fake_cli_dir.mkdir(parents=True)
            fake_prefix = Path(tmp) / "empty-prefix"

            with (
                mock.patch.object(rsdd, "CLI_DIR", fake_cli_dir),
                mock.patch.object(sys, "prefix", str(fake_prefix)),
                mock.patch.object(sys, "base_prefix", str(fake_prefix)),
                mock.patch("site.USER_BASE", str(fake_prefix)),
                mock.patch("sysconfig.get_path", return_value=str(fake_data)),
            ):
                self.assertEqual(rsdd._resolve_repo_root(), fake_share)
                self.assertEqual(rsdd.get_version(), "8.8.8")

            target_share = Path(tmp) / "dist-packages" / "share" / "rsdd"
            (target_share / "templates").mkdir(parents=True)
            with (
                mock.patch.object(rsdd, "CLI_DIR", fake_cli_dir),
                mock.patch.object(sys, "prefix", str(fake_prefix)),
                mock.patch.object(sys, "base_prefix", str(fake_prefix)),
                mock.patch("site.USER_BASE", str(fake_prefix)),
                mock.patch("sysconfig.get_path", return_value=str(fake_prefix)),
            ):
                self.assertEqual(rsdd._resolve_repo_root(), target_share)

    def test_wheel_install_smoke_in_isolated_venv(self) -> None:
        import importlib.util
        import os
        import subprocess

        expected_version = (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            venv_dir = base / "venv"
            wheel_dir = base / "wheel"
            smoke_dir = base / "smoke"
            wheel_dir.mkdir()
            smoke_dir.mkdir()
            # Simula proyecto destino con paquete local `scripts/` (anti-sombreo H02)
            (smoke_dir / "scripts").mkdir()
            (smoke_dir / "scripts" / "__init__.py").write_text("# local scripts pkg\n", encoding="utf-8")

            wheel_cmd = [sys.executable, "-m", "pip", "wheel", "--no-deps", "--wheel-dir", str(wheel_dir)]
            if importlib.util.find_spec("setuptools") is not None:
                wheel_cmd.append("--no-build-isolation")
            wheel_cmd.append(str(REPO_ROOT))
            subprocess.run(
                wheel_cmd,
                check=True,
                capture_output=True,
                text=True,
            )
            wheels = list(wheel_dir.glob("*.whl"))
            self.assertEqual(len(wheels), 1, f"Se esperaba 1 wheel, encontrados: {wheels}")

            subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
            bin_dir = venv_dir / ("Scripts" if os.name == "nt" else "bin")
            venv_py = bin_dir / ("python.exe" if os.name == "nt" else "python")
            venv_rsdd = bin_dir / ("rsdd.exe" if os.name == "nt" else "rsdd")

            subprocess.run(
                [str(venv_py), "-m", "pip", "install", "--no-deps", str(wheels[0])],
                check=True,
                capture_output=True,
                text=True,
            )

            ver_mod = subprocess.run(
                [str(venv_py), "-m", "rsdd", "--version"],
                cwd=smoke_dir,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn(f"rsdd {expected_version}", ver_mod.stdout)

            ver_bin = subprocess.run(
                [str(venv_rsdd), "--version"],
                cwd=smoke_dir,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn(f"rsdd {expected_version}", ver_bin.stdout)

            for cmd in (
                [str(venv_py), "-m", "rsdd", "init", "--target", str(smoke_dir), "--profile", "standard"],
                [str(venv_py), "-m", "rsdd", "check", "--spec-dir", "spec", "--root", "."],
                [str(venv_py), "-m", "rsdd", "lint", "--spec-dir", "spec", "--root", "."],
                [str(venv_py), "-m", "rsdd", "detect", "--root", "."],
            ):
                res = subprocess.run(cmd, cwd=smoke_dir, capture_output=True, text=True)
                self.assertEqual(res.returncode, 0, f"Fallo en {cmd}: stdout={res.stdout}\nstderr={res.stderr}")

    def test_review_check_scope_cli_strict_state_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rc_init = rsdd.main(["init", "--target", str(root), "--profile", "full"])
            self.assertEqual(rc_init, 0)
            with redirect_stdout(io.StringIO()):
                rc_new = rsdd.main(["change", "new", "demo-scope", "--level", "2", "--domains", "core", "--spec-dir", str(root / "spec")])
            self.assertEqual(rc_new, 0)
            prop = root / "spec" / "changes" / "001-demo-scope" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-demo-scope\nAutor: Dev | Estado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/**`\n",
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()):
                rc_sync = rsdd.main(["state", "sync", "--spec-dir", str(root / "spec")])
            self.assertEqual(rc_sync, 0)

            with redirect_stdout(io.StringIO()):
                rc_default = rsdd.main(
                    ["review", "check-scope", "001-demo-scope", "--spec-dir", str(root / "spec"), "--files", "spec/STATE.md"]
                )
            self.assertEqual(rc_default, 0)

            with redirect_stdout(io.StringIO()):
                rc_strict = rsdd.main(
                    ["review", "check-scope", "001-demo-scope", "--spec-dir", str(root / "spec"), "--files", "spec/STATE.md", "--strict-state"]
                )
            self.assertEqual(rc_strict, 1)

    def test_change_new_normalizes_matching_numeric_prefix_and_rejects_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(root), "--profile", "standard"])
            spec_dir = root / "spec"

            # Prefijo coincidente con el consecutivo (001-) se normaliza a 001-mi-cambio (no 001-001-...)
            with redirect_stdout(io.StringIO()):
                rc_match = rsdd.main(
                    ["change", "new", "001-mi-cambio", "--level", "1", "--spec-dir", str(spec_dir)]
                )
            self.assertEqual(rc_match, 0)
            self.assertTrue((spec_dir / "changes" / "001-mi-cambio" / "proposal.md").is_file())
            self.assertFalse((spec_dir / "changes" / "001-001-mi-cambio").exists())

            # Prefijo desajustado (099- cuando toca 002-) falla con mensaje claro
            err_buf = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_buf):
                rc_mismatch = rsdd.main(
                    ["change", "new", "099-otro", "--level", "1", "--spec-dir", str(spec_dir)]
                )
            self.assertEqual(rc_mismatch, 1)
            self.assertIn("002-", err_buf.getvalue())
            self.assertIn("otro", err_buf.getvalue())

    def test_pyproject_includes_python_314_classifier(self) -> None:
        raw = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        if sys.version_info >= (3, 11):
            import tomllib

            pyproject = tomllib.loads(raw)
            self.assertIn(
                "Programming Language :: Python :: 3.14",
                pyproject["project"]["classifiers"],
            )
        else:
            self.assertIn('"Programming Language :: Python :: 3.14"', raw)

    def test_review_check_scope_cli_strict_proposal_flag(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.name", "Test User"], cwd=root, check=True, capture_output=True)
            with redirect_stdout(io.StringIO()):
                rsdd.main(["init", "--target", str(root), "--profile", "standard"])
                rsdd.main(["change", "new", "demo-prop", "--level", "2", "--domains", "core", "--spec-dir", str(root / "spec")])
            prop = root / "spec" / "changes" / "001-demo-prop" / "proposal.md"
            draft = (
                "# PROPOSAL — 001-demo-prop\n"
                "Autor: Dev | Fecha: 2027-01-02 | Estado: DRAFT\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/**`\n\n"
                "## 8. Aprobación\n\n"
                "- Aprobado por: [Pendiente] | Fecha: [YYYY-MM-DD] | Nivel: 2.\n"
            )
            prop.write_text(draft, encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "draft"], cwd=root, check=True, capture_output=True)
            base_sha = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True
            ).stdout.strip()

            prop.write_text(
                draft.replace("Estado: DRAFT", "Estado: APPROVED").replace(
                    "- Aprobado por: [Pendiente] | Fecha: [YYYY-MM-DD] | Nivel: 2.",
                    "- Aprobado por: Roberto Lavalle | Fecha: 2027-01-02 | Nivel: 2.",
                ),
                encoding="utf-8",
            )
            (root / "src").mkdir()
            (root / "src" / "mod.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "approve+impl"], cwd=root, check=True, capture_output=True)

            with redirect_stdout(io.StringIO()):
                rc_default = rsdd.main(
                    ["review", "check-scope", "001-demo-prop", "--spec-dir", str(root / "spec"), "--base", base_sha]
                )
            self.assertEqual(rc_default, 0)

            with redirect_stdout(io.StringIO()):
                rc_strict = rsdd.main(
                    [
                        "review",
                        "check-scope",
                        "001-demo-prop",
                        "--spec-dir",
                        str(root / "spec"),
                        "--base",
                        base_sha,
                        "--strict-proposal",
                    ]
                )
            self.assertEqual(rc_strict, 1)


if __name__ == "__main__":
    unittest.main()
