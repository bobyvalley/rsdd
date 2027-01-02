#!/usr/bin/env python3
"""Tests unitarios para packs/toolkit/cli/rsdd_engine.py y sus subcomandos."""

from __future__ import annotations

import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

CLI_DIR = Path(__file__).resolve().parent
REPO_ROOT = CLI_DIR.parents[2]
SCRIPTS_DIR = REPO_ROOT / "scripts"
for extra in (CLI_DIR, SCRIPTS_DIR):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

import rsdd  # noqa: E402
import rsdd_check  # noqa: E402
import rsdd_engine  # noqa: E402

LIVING_SPEC = """# SPEC VIVA — Dominio: Auth

Owner del dominio: Roberto Lavalle
Última sincronización: 2026-11-27 (cambio 000-init)

## 1. Propósito y fronteras

- Qué resuelve: autenticación.

## 2. Requisitos funcionales y escenarios

### [AUTH-R01] Login

Descripción: valida credenciales.

- Escenario: éxito
  - Given usuario válido
  - When inicia sesión
  - Then entra al sistema

### [AUTH-R02] Logout

Descripción: cierra sesión.

- Escenario: cierre
  - Given sesión abierta
  - When cierra sesión
  - Then token revocado

## 3. Reglas de negocio e invariantes

- [INV-01] Nunca guardar contraseñas en texto plano.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-init | 2026-11-27 | Alta inicial |
"""


def _setup_change_repo(root: Path, *, level: int = 2) -> Path:
    with redirect_stdout(io.StringIO()):
        rsdd.main(["init", "--target", str(root), "--profile", "standard"])
    spec_dir = root / "spec"
    (spec_dir / "specs" / "auth").mkdir(parents=True, exist_ok=True)
    (spec_dir / "specs" / "auth" / "spec.md").write_text(LIVING_SPEC, encoding="utf-8")
    (spec_dir / "STATE.md").write_text(
        "# STATE\n\nÚltima actualización: 2026-11-27\nÚltima sincronización de specs: 2026-11-27 (000-init)\n",
        encoding="utf-8",
    )

    change_dir = spec_dir / "changes" / "001-auth-hardening"
    (change_dir / "specs" / "auth").mkdir(parents=True)
    axes_row = (
        "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
        "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n"
        "| **Total y nivel** | **5 → Nivel 2** | Override: Sí |\n"
        if level == 2
        else "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
        "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 0 | Uno |\n| E. Exposición | 1 | Usuarios |\n"
        "| **Total y nivel** | **3 → Nivel 1** | Override: No |\n"
    )
    (change_dir / "proposal.md").write_text(
        f"# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n| Eje | Puntuación | Justificación |\n|---|---|---|\n{axes_row}\n## 7. Preguntas abiertas\nNinguna.\n",
        encoding="utf-8",
    )
    (change_dir / "design.md").write_text("# DESIGN\n", encoding="utf-8")
    (change_dir / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")
    (change_dir / "specs" / "auth" / "spec.md").write_text(
        "# DELTA\n\n"
        "## ADDED\n"
        "### [AUTH-R03] Bloqueo temporal\n\n"
        "Descripción: bloquea tras 5 intentos.\n\n"
        "- Escenario: bloqueo\n  - Given 4 fallos\n  - When falla otra vez\n  - Then bloqueado\n\n"
        "## MODIFIED\n"
        "### [AUTH-R01] Login estricto\n"
        "Motivo del cambio: exigir MFA.\n\n"
        "Descripción: valida credenciales y MFA.\n\n"
        "- Escenario: éxito\n  - Given usuario con MFA\n  - When inicia sesión\n  - Then entra\n\n"
        "## REMOVED\n"
        "- `[AUTH-R02]` Logout: reemplazado por expiración.\n",
        encoding="utf-8",
    )
    (change_dir / "tasks.md").write_text(
        "# TASKS\n\n"
        "- [x] T02  Aplicar MFA\n      Cubre: [AUTH-R01]\n      Verificación: unittest\n      Dependencias: [T01]\n      Asignable a: [backend]\n      Estado: DONE\n\n"
        "- [x] T01  Añadir bloqueo\n      Cubre: [AUTH-R03]\n      Verificación: unittest\n      Dependencias: [Ninguna]\n      Asignable a: [backend]\n      Estado: DONE\n",
        encoding="utf-8",
    )
    return spec_dir


class RsddEngineTests(unittest.TestCase):
    def test_export_change_manifest_topological_order_and_scenarios(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest["schema_version"], "1.2")
            self.assertEqual(manifest["level"], 2)
            self.assertEqual(manifest["scope"], {"allowed_paths": [], "read_only_contracts": []})
            self.assertEqual(manifest["acceptance_criteria"], [])
            self.assertEqual(manifest["out_of_scope"], [])
            task_ids = [t["id"] for t in manifest["tasks"]]  # type: ignore[index]
            self.assertEqual(task_ids, ["T01", "T02"])
            auth_dom = manifest["domains"]["auth"]  # type: ignore[index]
            self.assertEqual(auth_dom["added"][0]["id"], "AUTH-R03")
            self.assertEqual(auth_dom["added"][0]["scenarios"][0]["given"], "4 fallos")

    def test_archive_change_dry_run_does_not_modify_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            res = rsdd_engine.archive_change(spec_dir, "001-auth-hardening", dry_run=True)
            self.assertTrue(res["dry_run"])
            self.assertTrue((spec_dir / "changes" / "001-auth-hardening").is_dir())
            self.assertNotIn("AUTH-R03", (spec_dir / "specs" / "auth" / "spec.md").read_text(encoding="utf-8"))

    def test_archive_change_merges_added_modified_removed_and_updates_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            results_file = root / "results.json"
            results_file.write_text(
                json.dumps(
                    {
                        "base": "aaa111",
                        "head": "bbb222",
                        "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK"}],
                        "matrix": [
                            {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                            {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                        ],
                        "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                    }
                ),
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()):
                rc_ev = rsdd.main(["evidence", "build", "001-auth-hardening", "--results", str(results_file), "--spec-dir", str(spec_dir)])
            self.assertEqual(rc_ev, 0)

            res = rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            self.assertFalse(res["dry_run"])
            living_text = (spec_dir / "specs" / "auth" / "spec.md").read_text(encoding="utf-8")
            self.assertIn("### [AUTH-R03]", living_text)
            self.assertIn("### [AUTH-R01] Login estricto", living_text)
            self.assertNotIn("### [AUTH-R02]", living_text)
            self.assertTrue((spec_dir / "archive" / "001-auth-hardening").is_dir())
            self.assertIn("001-auth-hardening", (spec_dir / "STATE.md").read_text(encoding="utf-8"))

            rep = rsdd_check.Report()
            rsdd_check.check_base(spec_dir, root, rep)
            rsdd_check.check_living_specs(spec_dir, rep)
            rsdd_check.check_changes(spec_dir, rep)
            rsdd_check.check_archive(spec_dir, rep)
            self.assertEqual(rep.errors, [], rep.errors)

    def test_evidence_build_generates_valid_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ev_path, rescaled = rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "gates": [{"name": "Lint", "command": "ruff check", "result": "OK"}],
                    "matrix": [{"criterion": "AUTH-R03", "verification": "test", "evidence": "OK"}],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            self.assertFalse(rescaled)
            rep = rsdd_check.Report()
            rsdd_check.validate_evidence_file(ev_path, "evidence.md", rep, check_pending=True)
            self.assertEqual(rep.errors, [])

    def test_evidence_build_detects_mandatory_rescaling(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root, level=1)
            results_file = root / "results.json"
            results_file.write_text(
                json.dumps({"observed_risk": {"a": 1, "b": 1, "c": 0, "d": 0, "e": 2}}),
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc = rsdd.main(["evidence", "build", "001-auth-hardening", "--results", str(results_file), "--spec-dir", str(spec_dir)])
            self.assertEqual(rc, 2)
            ev_text = (spec_dir / "changes" / "001-auth-hardening" / "evidence.md").read_text(encoding="utf-8")
            self.assertIn("Nivel final: 2", ev_text)

    def test_conformance_passes_archived_and_fails_non_compliant(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")

            with redirect_stdout(io.StringIO()):
                ok_rc = rsdd.main(["conformance", "--change", "001-auth-hardening", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(ok_rc, 0)

            # Romper spec viva eliminando AUTH-R03 para verificar que conformance falla
            living = spec_dir / "specs" / "auth" / "spec.md"
            living.write_text(LIVING_SPEC, encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                bad_rc = rsdd.main(["conformance", "--change", "001-auth-hardening", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(bad_rc, 1)

    def test_export_includes_objective_and_scope_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 1. Por qué\nEndurecer autenticación con MFA.\n\n"
                "## 3. Clasificación\n| Eje | Puntuación | Justificación |\n|---|---|---|\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/auth/**`, `tests/auth/**`.\n"
                "- Contratos de solo lectura (opcional): `contracts/auth.v1.md`.\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest["schema_version"], "1.2")
            self.assertEqual(manifest["objective"], "Endurecer autenticación con MFA.")
            self.assertEqual(
                manifest["scope"],
                {
                    "allowed_paths": ["src/auth/**", "tests/auth/**"],
                    "read_only_contracts": ["contracts/auth.v1.md"],
                },
            )
            self.assertEqual(manifest["acceptance_criteria"], [])
            self.assertEqual(manifest["out_of_scope"], [])

    def test_export_multiline_scope_acceptance_criteria_and_out_of_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 1. Por qué\nEndurecer autenticación con MFA.\n\n"
                "## 3. Clasificación\n| Eje | Puntuación | Justificación |\n|---|---|---|\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional):\n"
                "  - `src/auth/**`\n"
                "  - `tests/auth/**`\n"
                "- Contratos de solo lectura (opcional):\n"
                "  - `contracts/auth.v1.md`\n\n"
                "## 5. Criterios de aceptación (Given/When/Then) y RNF\n"
                "- [AUTH-R03] Escenario: bloqueo temporal\n"
                "  - Given 4 intentos fallidos\n"
                "  - When falla otra vez\n"
                "  - Then cuenta bloqueada\n"
                "- RNF: latencia p99 < 150 ms.\n\n"
                "## 6. Fuera de alcance de este cambio\n"
                "- Integración con proveedores SAML externos.\n"
                "- Cambios en el frontend móvil.\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest["schema_version"], "1.2")
            self.assertEqual(
                manifest["scope"],
                {
                    "allowed_paths": ["src/auth/**", "tests/auth/**"],
                    "read_only_contracts": ["contracts/auth.v1.md"],
                },
            )
            self.assertEqual(
                manifest["acceptance_criteria"],
                [
                    "[AUTH-R03] Escenario: bloqueo temporal\n- Given 4 intentos fallidos\n- When falla otra vez\n- Then cuenta bloqueada",
                    "RNF: latencia p99 < 150 ms.",
                ],
            )
            self.assertEqual(
                manifest["out_of_scope"],
                [
                    "Integración con proveedores SAML externos.",
                    "Cambios en el frontend móvil.",
                ],
            )

    def test_archive_change_cleans_active_changes_table_in_state(self) -> None:
        # Caso A: único cambio activo -> restaura | — | — | — | — | — | Ninguno |
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| 001-auth-hardening | N2 | auth | agente | IN_PROGRESS | Cerrar |\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("| — | — | — | — | — | Ninguno |", state_text)
            self.assertNotIn("| 001-auth-hardening |", state_text)
            self.assertIn("Última sincronización de specs:", state_text)
            self.assertIn("(001-auth-hardening)", state_text)

        # Caso B: otro cambio activo permanece intacto
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch2 = spec_dir / "changes" / "002-otro-cambio"
            (ch2 / "specs" / "core").mkdir(parents=True)
            (ch2 / "specs" / "core" / "spec.md").write_text("# DELTA\n", encoding="utf-8")
            (ch2 / "proposal.md").write_text(
                "# PROPOSAL — 002-otro-cambio\nAutor: agente | Fecha: 2026-11-28 | Estado: DRAFT\n\n"
                "| A. Alcance | 1 | d |\n| E. Exposición | 1 | u |\n| **Total y nivel** | **3 → Nivel 1** | No |\n",
                encoding="utf-8",
            )
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| 001-auth-hardening | N2 | auth | agente | IN_PROGRESS | Cerrar |\n"
                "| 002-otro-cambio | N1 | core | agente | DRAFT | Planificar |\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertNotIn("| 001-auth-hardening |", state_text)
            self.assertIn("| 002-otro-cambio | N1 | core | agente | DRAFT | Planificar |", state_text)
            self.assertNotIn("| — | — | — | — | — | Ninguno |", state_text)

    def test_clean_modified_block_strips_multiline_motivo(self) -> None:
        raw = (
            "### [VER-R11] Título\n\n"
            "Motivo del cambio: línea uno\n"
            "línea dos huérfana.\n\n"
            "Descripción: cuerpo limpio."
        )
        cleaned = rsdd_engine._clean_modified_block(raw)
        self.assertNotIn("Motivo del cambio", cleaned)
        self.assertNotIn("línea dos huérfana", cleaned)
        self.assertIn("Descripción: cuerpo limpio.", cleaned)

    def test_archive_change_creates_new_domain_living_spec_from_template(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            billing_delta = spec_dir / "changes" / "001-auth-hardening" / "specs" / "billing"
            billing_delta.mkdir(parents=True)
            (billing_delta / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n### [BILL-R01] Facturación básica\n\n"
                "Descripción: emite factura.\n\n"
                "- Escenario: emisión\n  - Given pedido pagado\n  - When cierra\n  - Then genera factura\n",
                encoding="utf-8",
            )
            tasks_file = spec_dir / "changes" / "001-auth-hardening" / "tasks.md"
            tasks_file.write_text(
                tasks_file.read_text(encoding="utf-8")
                + "\n- [x] T03  Facturación\n      Cubre: [BILL-R01]\n      Verificación: unittest\n      Dependencias: [T02]\n      Asignable a: [backend]\n      Estado: DONE\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "BILL-R01", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            living_billing = spec_dir / "specs" / "billing" / "spec.md"
            self.assertTrue(living_billing.is_file())
            self.assertIn("### [BILL-R01]", living_billing.read_text(encoding="utf-8"))
            with redirect_stdout(io.StringIO()):
                rc = rsdd.main(["conformance", "--change", "001-auth-hardening", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(rc, 0)

    def test_build_evidence_computes_real_sha256_diff_hash_in_git_repo(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.com"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True, capture_output=True)
            (root / "app.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "app.py"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "base"], check=True, capture_output=True)
            base_sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True).strip()

            (root / "app.py").write_text("x = 2\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "app.py"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "head"], check=True, capture_output=True)
            head_sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True).strip()

            ev_path, _, summary = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": base_sha,
                    "head": head_sha,
                    "matrix": [{"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"}],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            diff_hash = str(summary["diff_hash"])
            self.assertRegex(diff_hash, rf"^sha256:[0-9a-f]{{64}} \(`git diff {base_sha}\.\.{head_sha}`\)$")
            self.assertIn(diff_hash, ev_path.read_text(encoding="utf-8"))

    def test_archive_change_appends_event_to_state_last_action(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-28\n"
                "Última sincronización de specs: 2026-11-28 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| 001-auth-hardening | N2 | auth | agente | IN_PROGRESS | Cerrar |\n\n"
                "## 2. Última acción relevante\n\n"
                "- 2026-11-27: inicialización.\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("archivado cambio `001-auth-hardening` vía `rsdd change archive`", state_text)
            self.assertIn("- 2026-11-27: inicialización.", state_text)

    def test_sync_state_regenerates_active_table_and_preserves_human_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch2 = spec_dir / "changes" / "002-billing"
            (ch2 / "specs" / "billing").mkdir(parents=True)
            (ch2 / "proposal.md").write_text(
                "# PROPOSAL — 002-billing\nAutor: Ana | Fecha: 2026-11-28 | Estado: DRAFT\n\n"
                "| A. Alcance | 1 | d |\n| E. Exposición | 1 | u |\n| **Total y nivel** | **3 → Nivel 1** | No |\n",
                encoding="utf-8",
            )
            (spec_dir / "archive" / "000-init").mkdir(parents=True)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n| ID cambio |\n|---|\n| — |\n\n"
                "## 2. Última acción relevante\n\n- Nota humana que debe sobrevivir.\n\n"
                "## 4. Bloqueos abiertos (BLOCKED)\n\n- Bloqueo manual.\n",
                encoding="utf-8",
            )
            chk1 = rsdd_engine.sync_state(spec_dir, check_only=True)
            self.assertFalse(chk1["in_sync"])

            res = rsdd_engine.sync_state(spec_dir, check_only=False)
            self.assertTrue(res["in_sync"])
            self.assertTrue(res["changed"])
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("| 001-auth-hardening |", state_text)
            self.assertIn("| 002-billing |", state_text)
            self.assertIn("`000-init`", state_text)
            self.assertIn("- Nota humana que debe sobrevivir.", state_text)
            self.assertIn("- Bloqueo manual.", state_text)

            chk2 = rsdd_engine.sync_state(spec_dir, check_only=True)
            self.assertTrue(chk2["in_sync"])

    def test_archive_change_syncs_state_even_when_pr_never_edited_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| — | — | — | — | — | Ninguno |\n\n"
                "## 2. Última acción relevante\n\n- 2026-11-27: inicio.\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("| — | — | — | — | — | Ninguno |", state_text)
            self.assertIn("`001-auth-hardening`", state_text)
            self.assertIn("archivado cambio `001-auth-hardening`", state_text)
            self.assertTrue(rsdd_engine.sync_state(spec_dir, check_only=True)["in_sync"])

    def test_compute_metrics_on_repo_spec(self) -> None:
        metrics = rsdd_engine.compute_metrics(REPO_ROOT / "spec")
        self.assertEqual(metrics["metrics_version"], "1.0")
        self.assertGreaterEqual(int(metrics["living_specs_count"]), 4)  # type: ignore[arg-type]
        changes = metrics["changes"]  # type: ignore[index]
        self.assertGreaterEqual(int(changes["archived"]), 10)  # type: ignore[arg-type]
        tr = metrics["traceability"]  # type: ignore[index]
        self.assertEqual(tr["tasks_without_verification"], 0)
        self.assertEqual(tr["delta_reqs_uncovered_in_matrix"], 0)

    def test_compute_metrics_detects_rescaling_oversized_and_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root, level=1)
            tasks_lines = ["# TASKS\n"]
            for idx in range(1, 16):
                tasks_lines.append(
                    f"- [x] T{idx:02d} Tarea {idx}\n      Cubre: [AUTH-R03]\n      Verificación: unittest\n      Dependencias: [Ninguna]\n"
                )
            tasks_lines.append("- [ ] T16 Sin verif\n      Cubre: [AUTH-R01]\n      Dependencias: [Ninguna]\n")
            (spec_dir / "changes" / "001-auth-hardening" / "tasks.md").write_text(
                "\n".join(tasks_lines), encoding="utf-8"
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "review": {
                        "findings": [
                            {"id": "H01", "severity": "HIGH", "criterion": "AUTH-R03", "detail": "Fallo", "disposition": "fixed"},
                            {"id": "H02", "severity": "LOW", "criterion": "AUTH-R01", "detail": "Nota", "disposition": "accepted"},
                        ]
                    },
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            metrics = rsdd_engine.compute_metrics(spec_dir)
            self.assertEqual(metrics["size"]["oversized_changes"], ["001-auth-hardening"])  # type: ignore[index]
            self.assertEqual(metrics["rescaling"]["rescaled_count"], 1)  # type: ignore[index]
            self.assertEqual(metrics["traceability"]["tasks_without_verification"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["fixed"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["accepted"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["by_severity"]["HIGH"], 1)  # type: ignore[index]
            self.assertGreaterEqual(len(metrics["alerts"]), 2)  # type: ignore[arg-type]

    def test_export_filters_placeholder_constitution_gates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            (spec_dir / "CONSTITUTION.md").write_text(
                "# CONSTITUTION\n\n## 3. Calidad\n\n"
                "- `[comando, ej. npm test]`\n"
                "- `python -m unittest`\n",
                encoding="utf-8",
            )
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest["constitution_gates"], ["python -m unittest"])

    def test_evidence_build_updates_tasks_and_emits_structured_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            tasks_file = spec_dir / "changes" / "001-auth-hardening" / "tasks.md"
            tasks_file.write_text(
                "# TASKS\n\n"
                "- [ ] T01  Añadir bloqueo\n      Cubre: [AUTH-R03]\n      Verificación: unittest\n      Dependencias: [Ninguna]\n      Asignable a: [backend]\n      Estado: [PENDING | IN_PROGRESS | DONE]\n\n"
                "- [ ] T02  Aplicar MFA\n      Cubre: [AUTH-R01]\n      Verificación: unittest\n      Dependencias: [T01]\n      Asignable a: [backend]\n      Estado: PENDING\n",
                encoding="utf-8",
            )
            results_file = root / "results.json"
            json_out = root / "out" / "evidence.json"
            results_file.write_text(
                json.dumps(
                    {
                        "base": "aaa111",
                        "head": "bbb222",
                        "matrix": [
                            {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                            {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                        ],
                        "tasks": [
                            {"id": "T01", "status": "DONE"},
                            {"id": "T02", "status": "DONE"},
                        ],
                        "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                    }
                ),
                encoding="utf-8",
            )
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = rsdd.main(
                    [
                        "evidence",
                        "build",
                        "001-auth-hardening",
                        "--results",
                        str(results_file),
                        "--spec-dir",
                        str(spec_dir),
                        "--json",
                        "--json-out",
                        str(json_out),
                    ]
                )
            self.assertEqual(rc, 0)
            summary = json.loads(buf.getvalue())
            self.assertEqual(summary["schema_version"], "1.3")
            self.assertEqual(summary["tasks_updated"], ["T01", "T02"])
            self.assertTrue(json_out.is_file())
            self.assertEqual(json.loads(json_out.read_text(encoding="utf-8"))["change_id"], "001-auth-hardening")
            tasks_text = tasks_file.read_text(encoding="utf-8")
            self.assertIn("- [x] T01", tasks_text)
            self.assertIn("- [x] T02", tasks_text)
            self.assertNotIn("Estado: PENDING", tasks_text)
            self.assertNotIn("[PENDING | IN_PROGRESS | DONE]", tasks_text)
            ev_text = (spec_dir / "changes" / "001-auth-hardening" / "evidence.md").read_text(encoding="utf-8")
            self.assertIn("se sella al ejecutar `change archive`", ev_text)

    def test_archive_change_atomically_seals_log_evidence_and_tasks_checklist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            change_dir = spec_dir / "changes" / "001-auth-hardening"
            (change_dir / "log.md").write_text(
                "# LOG\n\nEstado final del cambio: [IN_PROGRESS | MERGED | ABANDONED]\n\n"
                "## Evidencia de cierre\n\n- [Enlace a evidence.md]\n",
                encoding="utf-8",
            )
            (change_dir / "tasks.md").write_text(
                (change_dir / "tasks.md").read_text(encoding="utf-8")
                + "\n## Checklist de cierre del cambio (Pasos 8 y 9)\n\n"
                "- [ ] Capa 1 en verde\n- [ ] `STATE.md` actualizado\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            arch = spec_dir / "archive" / "001-auth-hardening"
            log_text = (arch / "log.md").read_text(encoding="utf-8")
            self.assertIn("Estado final del cambio: MERGED", log_text)
            self.assertNotIn("[Enlace a", log_text)
            ev_text = (arch / "evidence.md").read_text(encoding="utf-8")
            self.assertIn("Cambio archivado en: `spec/archive/001-auth-hardening/`.", ev_text)
            self.assertNotIn("se sella al ejecutar", ev_text)
            tasks_text = (arch / "tasks.md").read_text(encoding="utf-8")
            self.assertIn("- [x] Capa 1 en verde", tasks_text)
            self.assertIn("- [x] `STATE.md` actualizado", tasks_text)
            with redirect_stdout(io.StringIO()):
                rc = rsdd.main(["conformance", "--change", "001-auth-hardening", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(rc, 0)

    def test_build_evidence_computes_real_sha256_diff_hash_in_git_repo(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.com"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True, capture_output=True)
            (root / "app.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "app.py"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "base"], check=True, capture_output=True)
            base_sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True).strip()

            (root / "app.py").write_text("x = 2\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "app.py"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "head"], check=True, capture_output=True)
            head_sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True).strip()

            ev_path, _, summary = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": base_sha,
                    "head": head_sha,
                    "matrix": [{"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"}],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            diff_hash = str(summary["diff_hash"])
            self.assertRegex(diff_hash, rf"^sha256:[0-9a-f]{{64}} \(`git diff {base_sha}\.\.{head_sha}`\)$")
            self.assertIn(diff_hash, ev_path.read_text(encoding="utf-8"))

    def test_archive_change_appends_event_to_state_last_action(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-28\n"
                "Última sincronización de specs: 2026-11-28 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| 001-auth-hardening | N2 | auth | agente | IN_PROGRESS | Cerrar |\n\n"
                "## 2. Última acción relevante\n\n"
                "- 2026-11-27: inicialización.\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("archivado cambio `001-auth-hardening` vía `rsdd change archive`", state_text)
            self.assertIn("- 2026-11-27: inicialización.", state_text)

    def test_sync_state_regenerates_active_table_and_preserves_human_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch2 = spec_dir / "changes" / "002-billing"
            (ch2 / "specs" / "billing").mkdir(parents=True)
            (ch2 / "proposal.md").write_text(
                "# PROPOSAL — 002-billing\nAutor: Ana | Fecha: 2026-11-28 | Estado: DRAFT\n\n"
                "| A. Alcance | 1 | d |\n| E. Exposición | 1 | u |\n| **Total y nivel** | **3 → Nivel 1** | No |\n",
                encoding="utf-8",
            )
            (spec_dir / "archive" / "000-init").mkdir(parents=True)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n| ID cambio |\n|---|\n| — |\n\n"
                "## 2. Última acción relevante\n\n- Nota humana que debe sobrevivir.\n\n"
                "## 4. Bloqueos abiertos (BLOCKED)\n\n- Bloqueo manual.\n",
                encoding="utf-8",
            )
            chk1 = rsdd_engine.sync_state(spec_dir, check_only=True)
            self.assertFalse(chk1["in_sync"])

            res = rsdd_engine.sync_state(spec_dir, check_only=False)
            self.assertTrue(res["in_sync"])
            self.assertTrue(res["changed"])
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("| 001-auth-hardening |", state_text)
            self.assertIn("| 002-billing |", state_text)
            self.assertIn("`000-init`", state_text)
            self.assertIn("- Nota humana que debe sobrevivir.", state_text)
            self.assertIn("- Bloqueo manual.", state_text)

            chk2 = rsdd_engine.sync_state(spec_dir, check_only=True)
            self.assertTrue(chk2["in_sync"])

    def test_archive_change_syncs_state_even_when_pr_never_edited_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "STATE.md").write_text(
                "# STATE\n\n"
                "Última actualización: 2026-11-27\n"
                "Última sincronización de specs: 2026-11-27 (000-init)\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| — | — | — | — | — | Ninguno |\n\n"
                "## 2. Última acción relevante\n\n- 2026-11-27: inicio.\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            state_text = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("| — | — | — | — | — | Ninguno |", state_text)
            self.assertIn("`001-auth-hardening`", state_text)
            self.assertIn("archivado cambio `001-auth-hardening`", state_text)
            self.assertTrue(rsdd_engine.sync_state(spec_dir, check_only=True)["in_sync"])

    def test_compute_metrics_on_repo_spec(self) -> None:
        metrics = rsdd_engine.compute_metrics(REPO_ROOT / "spec")
        self.assertEqual(metrics["metrics_version"], "1.0")
        self.assertGreaterEqual(int(metrics["living_specs_count"]), 4)  # type: ignore[arg-type]
        changes = metrics["changes"]  # type: ignore[index]
        self.assertGreaterEqual(int(changes["archived"]), 10)  # type: ignore[arg-type]
        tr = metrics["traceability"]  # type: ignore[index]
        self.assertEqual(tr["tasks_without_verification"], 0)
        self.assertEqual(tr["delta_reqs_uncovered_in_matrix"], 0)

    def test_compute_metrics_detects_rescaling_oversized_and_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root, level=1)
            tasks_lines = ["# TASKS\n"]
            for idx in range(1, 16):
                tasks_lines.append(
                    f"- [x] T{idx:02d} Tarea {idx}\n      Cubre: [AUTH-R03]\n      Verificación: unittest\n      Dependencias: [Ninguna]\n"
                )
            tasks_lines.append("- [ ] T16 Sin verif\n      Cubre: [AUTH-R01]\n      Dependencias: [Ninguna]\n")
            (spec_dir / "changes" / "001-auth-hardening" / "tasks.md").write_text(
                "\n".join(tasks_lines), encoding="utf-8"
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "review": {
                        "findings": [
                            {"id": "H01", "severity": "HIGH", "criterion": "AUTH-R03", "detail": "Fallo", "disposition": "fixed"},
                            {"id": "H02", "severity": "LOW", "criterion": "AUTH-R01", "detail": "Nota", "disposition": "accepted"},
                        ]
                    },
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            metrics = rsdd_engine.compute_metrics(spec_dir)
            self.assertEqual(metrics["size"]["oversized_changes"], ["001-auth-hardening"])  # type: ignore[index]
            self.assertEqual(metrics["rescaling"]["rescaled_count"], 1)  # type: ignore[index]
            self.assertEqual(metrics["traceability"]["tasks_without_verification"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["fixed"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["accepted"], 1)  # type: ignore[index]
            self.assertEqual(metrics["findings"]["by_severity"]["HIGH"], 1)  # type: ignore[index]
            self.assertGreaterEqual(len(metrics["alerts"]), 2)  # type: ignore[arg-type]

    def test_lint_quality_detects_ambiguous_specs_trivial_scenarios_and_fake_tests(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (spec_dir / "specs" / "auth" / "spec.md").write_text(
                "# SPEC VIVA — Dominio: Auth\n\n"
                "### [AUTH-R01] Login\n\n"
                "Descripción: el sistema responde rápido.\n\n"
                "- Escenario: malo\n"
                "  - Given usuario válido\n"
                "  - When inicia sesión\n"
                "  - Then TBD\n",
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / "tests" / "test_sample.py").write_text(
                "import unittest\n\n"
                "class DemoTests(unittest.TestCase):\n"
                "    def test_tautology(self):\n"
                "        assert True\n\n"
                "    def test_empty(self):\n"
                "        x = 1 + 1\n\n"
                "    def test_valid(self):\n"
                "        self.assertEqual(2 + 2, 4)\n",
                encoding="utf-8",
            )
            (root / "tests" / "DemoTest.java").write_text(
                "class DemoTest { void t() { assertTrue(true); } }\n",
                encoding="utf-8",
            )
            res = rsdd_engine.lint_quality(spec_dir, root)
            spec_codes = {f["code"] for f in res["spec_findings"]}  # type: ignore[index]
            test_codes = {f["code"] for f in res["test_findings"]}  # type: ignore[index]
            self.assertIn("SPEC-TRIVIAL-SCENARIO", spec_codes)
            self.assertIn("SPEC-AMBIGUOUS-TERM", spec_codes)
            self.assertIn("TEST-TAUTOLOGY", test_codes)
            self.assertIn("TEST-NO-ASSERTION", test_codes)
            self.assertGreaterEqual(res["summary"]["high"], 3)  # type: ignore[index]
            self.assertEqual(res["summary"]["medium"], 1)  # type: ignore[index]

    def test_lint_quality_scans_java_it_tests_and_empty_at_test_methods(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = root / "spec"
            (spec_dir / "specs" / "core").mkdir(parents=True)
            (spec_dir / "specs" / "core" / "spec.md").write_text(
                "# SPEC VIVA\n\n### [CORE-R01] Regla\n\n- Escenario: ok\n  - Given entrada\n  - When procesa\n  - Then responde 200\n",
                encoding="utf-8",
            )
            tests_dir = root / "src" / "test" / "java"
            tests_dir.mkdir(parents=True)
            (tests_dir / "OrderIT.java").write_text(
                "class OrderIT {\n"
                "    @Test\n"
                "    void tautology() {\n"
                "        assertTrue(true);\n"
                "    }\n"
                "}\n",
                encoding="utf-8",
            )
            (tests_dir / "EmptyTests.java").write_text(
                "class EmptyTests {\n"
                "    @Test\n"
                "    void noAssertions() {\n"
                "        // solo un comentario con assert mencionado\n"
                "        int x = 1 + 1;\n"
                "    }\n"
                "\n"
                "    @Test\n"
                "    void withAssertThat() {\n"
                "        assertThat(2).isEqualTo(2);\n"
                "    }\n"
                "\n"
                "    @Test\n"
                "    void withVerify() {\n"
                "        verify(service).save();\n"
                "    }\n"
                "\n"
                "    @Test(expected = IllegalArgumentException.class)\n"
                "    void expectedException() {\n"
                "        service.parse(null);\n"
                "    }\n"
                "\n"
                "    @Test\n"
                "    @DisplayName(\"creates order without assertions\")\n"
                "    void annotatedEmptyMethod() {\n"
                "        int y = 2;\n"
                "    }\n"
                "\n"
                "    @Test\n"
                "    void withCharQuoteAndTextBlock() {\n"
                "        char q = '\"';\n"
                "        char b = '{';\n"
                "        String json = \"\"\"\n"
                "            {\"k\": \"v\"}\n"
                "            \"\"\";\n"
                "        assertEquals('\"', q);\n"
                "    }\n"
                "\n"
                "    @Test\n"
                "    void withVerifyNoInteractions() {\n"
                "        verifyNoInteractions(repo);\n"
                "    }\n"
                "}\n",
                encoding="utf-8",
            )
            res = rsdd_engine.lint_quality(spec_dir, root)
            findings = res["test_findings"]  # type: ignore[assignment]
            taut = [f for f in findings if f["code"] == "TEST-TAUTOLOGY"]
            no_assert = [f for f in findings if f["code"] == "TEST-NO-ASSERTION"]
            self.assertEqual(len(taut), 1, findings)
            self.assertTrue(taut[0]["file"].endswith("OrderIT.java"), taut)
            self.assertEqual(len(no_assert), 2, findings)
            details = [str(f["detail"]) for f in no_assert]
            self.assertTrue(any("noAssertions" in d for d in details), details)
            self.assertTrue(any("annotatedEmptyMethod" in d for d in details), details)
            self.assertFalse(any("DisplayName" in d for d in details), details)

    def test_lint_quality_clean_on_rsdd_repo(self) -> None:
        res = rsdd_engine.lint_quality(REPO_ROOT / "spec", REPO_ROOT)
        self.assertEqual(res["summary"]["high"], 0, res)  # type: ignore[index]
        self.assertEqual(res["summary"]["medium"], 0, res)  # type: ignore[index]

    def test_check_diff_scope_enforces_allowed_paths_and_read_only_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional):\n  - `src/auth/**`\n  - `tests/`\n"
                "- Contratos de solo lectura (opcional):\n  - `contracts/auth.v1.md`\n",
                encoding="utf-8",
            )
            ok = rsdd_engine.check_diff_scope(
                spec_dir, "001-auth-hardening", files=["src/auth/login.py", "tests/test_login.py"]
            )
            self.assertTrue(ok["compliant"], ok)

            bad = rsdd_engine.check_diff_scope(
                spec_dir,
                "001-auth-hardening",
                files=["src/billing/pay.py", "contracts/auth.v1.md", "spec/archive/000/log.md"],
            )
            self.assertFalse(bad["compliant"])
            self.assertEqual(len(bad["violations"]), 3)  # type: ignore[arg-type]

    def test_build_review_pack_generates_clean_context_and_adversarial_checklist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            pack = rsdd_engine.build_review_pack(
                spec_dir, "001-auth-hardening", files=["src/auth/login.py"]
            )
            self.assertEqual(pack["change_id"], "001-auth-hardening")
            self.assertEqual(len(pack["adversarial_questions"]), 6)  # type: ignore[arg-type]
            self.assertTrue(
                any("falsabilidad" in str(q) for q in pack["adversarial_questions"]),  # type: ignore[attr-defined]
                pack["adversarial_questions"],
            )
            self.assertGreaterEqual(len(pack["constitution_rules"]), 1)  # type: ignore[arg-type]
            self.assertGreaterEqual(len(pack["checklist"]), 1)  # type: ignore[arg-type]
            md = rsdd_engine.format_review_pack_markdown(pack)
            self.assertIn("REVIEW PACK (Capa 3 — Contexto limpio)", md)
            self.assertIn("Preguntas adversariales obligatorias", md)

    def test_build_evidence_rejects_self_review_and_formats_exit_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            with self.assertRaisesRegex(ValueError, "INV-05"):
                rsdd_engine.build_evidence_with_summary(
                    spec_dir,
                    "001-auth-hardening",
                    {
                        "implementer": "agent-alpha",
                        "gates": [{"name": "Tests", "command": "python -m unittest", "exit_code": 0}],
                        "review": {"reviewer": "`agent-alpha`.", "result": "aprobado"},
                    },
                )
            with self.assertRaisesRegex(ValueError, "sin comando ejecutable"):
                rsdd_engine.build_evidence_with_summary(
                    spec_dir,
                    "001-auth-hardening",
                    {
                        "implementer": "agent-alpha",
                        "gates": [{"name": "Tests", "command": "N/A", "result": "OK"}],
                        "review": {"reviewer": "agent-beta", "result": "aprobado"},
                    },
                )

            ev_path, _, summary = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {
                    "implementer": "agent-alpha",
                    "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK", "exit_code": 0}],
                    "matrix": [{"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"}],
                    "review": {"reviewer": "agent-beta", "result": "aprobado"},
                },
            )
            self.assertEqual(summary["implementer"], "agent-alpha")
            ev_txt = ev_path.read_text(encoding="utf-8")
            self.assertIn("- Responsable: agent-alpha.", ev_txt)
            self.assertIn("OK (exit=0)", ev_txt)

    def test_check_diff_scope_detects_spec_drift_during_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            bad = rsdd_engine.check_diff_scope(
                spec_dir,
                "001-auth-hardening",
                files=[
                    "spec/specs/auth/spec.md",
                    "spec/changes/001-auth-hardening/proposal.md",
                    "spec/changes/001-auth-hardening/specs/auth/spec.md",
                ],
            )
            self.assertFalse(bad["compliant"])
            self.assertEqual(len(bad["violations"]), 3)  # type: ignore[arg-type]
            self.assertTrue(all(v["code"] == "SPEC-DRIFT-DURING-BUILD" for v in bad["violations"]))  # type: ignore[attr-defined]

            allowed_exec = rsdd_engine.check_diff_scope(
                spec_dir,
                "001-auth-hardening",
                files=[
                    "spec/changes/001-auth-hardening/tasks.md",
                    "spec/changes/001-auth-hardening/log.md",
                    "spec/changes/001-auth-hardening/evidence.md",
                ],
            )
            self.assertTrue(allowed_exec["compliant"], allowed_exec)

            explicit = rsdd_engine.check_diff_scope(
                spec_dir,
                "001-auth-hardening",
                files=["spec/specs/auth/spec.md"],
                allow_spec_drift=True,
            )
            self.assertTrue(explicit["compliant"], explicit)

    def test_build_review_pack_includes_scoped_security_for_exposure_and_repair_brief(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            pack_e2 = rsdd_engine.build_review_pack(
                spec_dir, "001-auth-hardening", files=["src/auth/login.py"]
            )
            self.assertEqual(pack_e2["review_pack_version"], "1.1")
            self.assertEqual(pack_e2["exposure"], 2)
            self.assertEqual(len(pack_e2["security_checklist"]), 5)  # type: ignore[arg-type]
            self.assertEqual(
                pack_e2["repair_brief_template"]["verdicts"],  # type: ignore[index]
                ["accept", "revise", "block"],
            )
            md_e2 = rsdd_engine.format_review_pack_markdown(pack_e2)
            self.assertIn("## 5. Checklist de seguridad acotada al diff", md_e2)
            self.assertIn("### Implementation Repair Brief", md_e2)
            self.assertNotIn("No aplica (eje E = 0)", md_e2)

            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 3. Clasificación de riesgo (ejes A–E)\n"
                "| Eje | Puntuación (0–2) | Justificación |\n|---|---:|---|\n"
                "| A. Alcance | 1 | Un dominio |\n"
                "| B. Reversibilidad | 1 | Reversible |\n"
                "| C. Incertidumbre | 1 | Baja |\n"
                "| D. Personas | 0 | Solo |\n"
                "| E. Exposición | 0 | Sin exposición |\n"
                "| **Total y nivel** | **3** | **Nivel 1** |\n",
                encoding="utf-8",
            )
            pack_e0 = rsdd_engine.build_review_pack(
                spec_dir, "001-auth-hardening", files=["src/auth/login.py"]
            )
            self.assertEqual(pack_e0["exposure"], 0)
            self.assertEqual(pack_e0["security_checklist"], [])
            md_e0 = rsdd_engine.format_review_pack_markdown(pack_e0)
            self.assertIn("No aplica (eje E = 0).", md_e0)

    def test_lint_baseline_ratchet_allows_inherited_blocks_new_and_refuses_upward_update(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (root / "tests").mkdir()
            test_file = root / "tests" / "test_legacy.py"
            test_file.write_text(
                "import unittest\n\n"
                "class LegacyTests(unittest.TestCase):\n"
                "    def test_legacy_tautology(self):\n"
                "        assert True\n",
                encoding="utf-8",
            )
            baseline_path = spec_dir / "lint-baseline.json"
            res1 = rsdd_engine.lint_quality(spec_dir, root)
            initial_total = len(res1["spec_findings"]) + len(res1["test_findings"])  # type: ignore[arg-type]
            upd1 = rsdd_engine.update_lint_baseline(res1, baseline_path)
            self.assertEqual(upd1["total"], initial_total)

            # Mover líneas no debe romper el baseline
            test_file.write_text(
                "import unittest\n\n\n\n"
                "class LegacyTests(unittest.TestCase):\n"
                "    def test_legacy_tautology(self):\n"
                "        assert True\n",
                encoding="utf-8",
            )
            res_moved = rsdd_engine.lint_quality(spec_dir, root)
            filtered_moved = rsdd_engine.apply_lint_baseline(res_moved, baseline_path)
            self.assertEqual(filtered_moved["baseline"]["inherited"], initial_total)  # type: ignore[index]
            self.assertEqual(filtered_moved["baseline"]["new"], 0)  # type: ignore[index]
            self.assertEqual(filtered_moved["summary"]["high"], 0)  # type: ignore[index]

            # Añadir deuda nueva sí debe fallar y bloquear --update-baseline
            test_file.write_text(
                "import unittest\n\n"
                "class LegacyTests(unittest.TestCase):\n"
                "    def test_legacy_tautology(self):\n"
                "        assert True\n\n"
                "    def test_new_tautology(self):\n"
                "        assert True\n",
                encoding="utf-8",
            )
            res_added = rsdd_engine.lint_quality(spec_dir, root)
            filtered_added = rsdd_engine.apply_lint_baseline(res_added, baseline_path)
            self.assertEqual(filtered_added["baseline"]["new"], 1)  # type: ignore[index]
            self.assertEqual(filtered_added["summary"]["high"], 1)  # type: ignore[index]
            with self.assertRaisesRegex(ValueError, "trinquete"):
                rsdd_engine.update_lint_baseline(res_added, baseline_path)

            # Pagar la deuda permite bajar el trinquete
            test_file.write_text(
                "import unittest\n\n"
                "class LegacyTests(unittest.TestCase):\n"
                "    def test_clean(self):\n"
                "        self.assertEqual(2 + 2, 4)\n",
                encoding="utf-8",
            )
            res_clean = rsdd_engine.lint_quality(spec_dir, root)
            filtered_clean = rsdd_engine.apply_lint_baseline(res_clean, baseline_path)
            self.assertEqual(filtered_clean["baseline"]["resolved"], 1)  # type: ignore[index]
            upd_clean = rsdd_engine.update_lint_baseline(res_clean, baseline_path)
            self.assertEqual(upd_clean["total"], initial_total - 1)
            self.assertEqual(upd_clean["resolved"], 1)

    def test_detect_stack_identifies_python_node_java_and_ci(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pyproject.toml").write_text("[tool.ruff]\n[tool.pytest.ini_options]\n", encoding="utf-8")
            (root / "uv.lock").write_text("", encoding="utf-8")
            (root / "package.json").write_text('{"scripts": {"test": "vitest run"}}', encoding="utf-8")
            (root / "tsconfig.json").write_text("{}", encoding="utf-8")
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "ci.yml").write_text("name: CI\n", encoding="utf-8")

            info = rsdd_engine.detect_stack(root)
            self.assertIn("python", info["stacks"])  # type: ignore[operator]
            self.assertIn("node", info["stacks"])  # type: ignore[operator]
            self.assertIn("typescript", info["stacks"])  # type: ignore[operator]
            self.assertIn("uv", info["package_managers"])  # type: ignore[operator]
            self.assertIn("ruff", info["linters"])  # type: ignore[operator]
            self.assertIn("github-actions", info["ci"])  # type: ignore[operator]
            cmds = [g["command"] for g in info["suggested_gates"]]  # type: ignore[attr-defined]
            self.assertIn("ruff check .", cmds)
            self.assertIn("pytest", cmds)
            self.assertIn("npx tsc --noEmit", cmds)
            self.assertIn("npm test", cmds)

    def test_detect_stack_maven_plugins_and_wrapper_preference(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root_min = Path(tmp) / "min"
            root_min.mkdir()
            (root_min / "pom.xml").write_text("<project></project>", encoding="utf-8")
            info_min = rsdd_engine.detect_stack(root_min)
            self.assertIn("java-maven", info_min["stacks"])  # type: ignore[operator]
            self.assertIn("maven", info_min["package_managers"])  # type: ignore[operator]
            gates_min = info_min["suggested_gates"]  # type: ignore[assignment]
            self.assertIn({"gate": "Tests", "command": "mvn test"}, gates_min)
            self.assertFalse(any(g["command"].startswith("./mvnw") for g in gates_min))

            root_full = Path(tmp) / "full"
            root_full.mkdir()
            (root_full / "pom.xml").write_text(
                "<project><dependencies>"
                "<dependency><artifactId>testcontainers-postgresql</artifactId></dependency>"
                "<dependency><artifactId>archunit-junit5</artifactId></dependency>"
                "</dependencies><build><plugins>"
                "<plugin><artifactId>maven-failsafe-plugin</artifactId></plugin>"
                "<plugin><artifactId>maven-checkstyle-plugin</artifactId></plugin>"
                "<plugin><artifactId>spotbugs-maven-plugin</artifactId></plugin>"
                "<plugin><artifactId>spotless-maven-plugin</artifactId></plugin>"
                "</plugins></build></project>",
                encoding="utf-8",
            )
            info_full = rsdd_engine.detect_stack(root_full)
            gates_full = info_full["suggested_gates"]  # type: ignore[assignment]
            self.assertIn({"gate": "Tests", "command": "mvn test"}, gates_full)
            self.assertIn({"gate": "Integración", "command": "mvn verify"}, gates_full)
            self.assertIn({"gate": "Arquitectura", "command": "mvn test"}, gates_full)
            self.assertIn({"gate": "Lint", "command": "mvn checkstyle:check"}, gates_full)
            self.assertIn({"gate": "Lint", "command": "mvn spotbugs:check"}, gates_full)
            self.assertIn({"gate": "Lint", "command": "mvn spotless:check"}, gates_full)
            self.assertIn("checkstyle", info_full["linters"])  # type: ignore[operator]
            self.assertIn("spotbugs", info_full["linters"])  # type: ignore[operator]
            self.assertIn("spotless", info_full["linters"])  # type: ignore[operator]
            self.assertFalse(any("./mvnw" in g["command"] for g in gates_full))

            root_wrap = Path(tmp) / "wrap"
            root_wrap.mkdir()
            (root_wrap / "pom.xml").write_text(
                "<project><artifactId>maven-failsafe-plugin</artifactId></project>",
                encoding="utf-8",
            )
            (root_wrap / "mvnw").write_text("#!/bin/sh\n", encoding="utf-8")
            info_wrap = rsdd_engine.detect_stack(root_wrap)
            gates_wrap = info_wrap["suggested_gates"]  # type: ignore[assignment]
            self.assertIn({"gate": "Tests", "command": "./mvnw test"}, gates_wrap)
            self.assertIn({"gate": "Integración", "command": "./mvnw verify"}, gates_wrap)

    def test_conformance_verify_diff_hash_passes_on_matching_commit_and_fails_on_tampered_hash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (root / "AGENTS.md").write_text("# AGENTS\n", encoding="utf-8")
            (root / "app.py").write_text("x = 1\n", encoding="utf-8")

            def _git(*args: str) -> str:
                res = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)
                return res.stdout.strip()

            _git("init")
            _git("config", "user.email", "test@example.com")
            _git("config", "user.name", "Test")
            _git("add", "-A")
            _git("commit", "-m", "base")
            base_sha = _git("rev-parse", "--short", "HEAD")

            (root / "app.py").write_text("x = 2\n", encoding="utf-8")
            _git("add", "app.py")
            _git("commit", "-m", "impl")
            head_sha = _git("rev-parse", "--short", "HEAD")

            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": base_sha,
                    "head": head_sha,
                    "implementer": "agent-dev",
                    "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK", "exit_code": 0}],
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "review": {"reviewer": "agent-reviewer", "result": "aprobado"},
                    "tasks": [
                        {"id": "T01", "status": "DONE"},
                        {"id": "T02", "status": "DONE"},
                    ],
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-auth-hardening")

            ok_rep = rsdd_engine.check_runtime_conformance(
                spec_dir, root, "001-auth-hardening", verify_diff_hash=True
            )
            self.assertEqual(ok_rep.errors, [], ok_rep.errors)

            ev_file = spec_dir / "archive" / "001-auth-hardening" / "evidence.md"
            ev_txt = ev_file.read_text(encoding="utf-8")
            tampered = re.sub(r"sha256:[0-9a-f]{64}", "sha256:" + ("0" * 64), ev_txt, count=1)
            ev_file.write_text(tampered, encoding="utf-8")

            bad_rep = rsdd_engine.check_runtime_conformance(
                spec_dir, root, "001-auth-hardening", verify_diff_hash=True
            )
            self.assertTrue(any("no coincide" in e for e in bad_rep.errors), bad_rep.errors)

    def test_lint_quality_detects_secret_leaks_without_echoing_value(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            fake_key = "sk-" + "a" * 24
            fake_aws = "AKIA" + "1" * 16
            (spec_dir / "changes" / "001-auth-hardening" / "log.md").write_text(
                f"# LOG\n\nToken de prueba: {fake_key}\n",
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / "tests" / "test_secret_sample.py").write_text(
                "import unittest\n\n"
                "class SecretTests(unittest.TestCase):\n"
                "    def test_ok(self):\n"
                f"        key = '{fake_aws}'\n"
                "        self.assertTrue(bool(key))\n",
                encoding="utf-8",
            )
            res = rsdd_engine.lint_quality(spec_dir, root)
            spec_codes = {f["code"] for f in res["spec_findings"]}  # type: ignore[index]
            test_codes = {f["code"] for f in res["test_findings"]}  # type: ignore[index]
            self.assertIn("SPEC-SECRET-LEAK", spec_codes)
            self.assertIn("TEST-SECRET-LEAK", test_codes)
            all_details = " ".join(
                str(f["detail"]) for f in [*res["spec_findings"], *res["test_findings"]]  # type: ignore[index]
            )
            self.assertNotIn(fake_key, all_details)
            self.assertNotIn(fake_aws, all_details)

    def test_compute_metrics_alerts_when_active_changes_exceed_wip_limit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            for cid in ("002-extra-a", "003-extra-b"):
                ch = spec_dir / "changes" / cid
                ch.mkdir(parents=True)
                (ch / "proposal.md").write_text("# PROPOSAL\nNivel 1\n", encoding="utf-8")

            m_alert = rsdd_engine.compute_metrics(spec_dir, max_active_wip=2)
            self.assertEqual(m_alert["changes"]["max_wip"], 2)  # type: ignore[index]
            self.assertTrue(
                any("límite WIP 2" in str(a) for a in m_alert["alerts"]),  # type: ignore[attr-defined]
                m_alert["alerts"],
            )

            m_ok = rsdd_engine.compute_metrics(spec_dir, max_active_wip=3)
            self.assertFalse(
                any("límite WIP" in str(a) for a in m_ok["alerts"]),  # type: ignore[attr-defined]
                m_ok["alerts"],
            )

    def test_parent_export_state_sync_grouping_and_close_check_blocks_parent_with_active_child(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "implementer": "dev-a",
                    "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK", "exit_code": 0}],
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                    ],
                    "review": {"reviewer": "rev-b", "result": "aprobado"},
                    "tasks": [{"id": "T01", "status": "DONE"}, {"id": "T02", "status": "DONE"}],
                },
            )
            child = spec_dir / "changes" / "002-auth-subtask"
            child.mkdir(parents=True)
            (child / "proposal.md").write_text(
                "# PROPOSAL — 002-auth-subtask\nAutor: Dev | Estado: DRAFT\nPadre: 001-auth-hardening\n\n"
                "## 3. Clasificación\n| **Total y nivel** | **3 → Nivel 1** | Override: No |\n",
                encoding="utf-8",
            )
            (child / "tasks.md").write_text("- [ ] T01 Sub\n      Cubre: [AUTH-R01]\n      Verificación: test\n", encoding="utf-8")
            (child / "log.md").write_text("# LOG\nEstado final del cambio: IN_PROGRESS\n", encoding="utf-8")

            manifest_child = rsdd_engine.export_change_manifest(spec_dir, "002-auth-subtask")
            self.assertEqual(manifest_child["parent"], "001-auth-hardening")

            (spec_dir / "STATE.md").write_text(
                "# STATE\n\nÚltima actualización: 2026-11-27\nÚltima sincronización de specs: 2026-11-27\n\n"
                "## 1. Cambios activos\n\n## 2. Última acción relevante\n",
                encoding="utf-8",
            )
            sync_res = rsdd_engine.sync_state(spec_dir)
            self.assertEqual(sync_res["parents"], {"002-auth-subtask": "001-auth-hardening"})
            state_txt = (spec_dir / "STATE.md").read_text(encoding="utf-8")
            self.assertIn("↳ 002-auth-subtask (padre: 001-auth-hardening)", state_txt)

            cc_parent = rsdd.close_check(spec_dir, "001-auth-hardening")
            self.assertTrue(any("hijos activos" in e for e in cc_parent.errors), cc_parent.errors)

    def test_lint_quality_warns_on_oversized_tasks_and_delta_granularity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch = spec_dir / "changes" / "001-auth-hardening"
            many_tasks = "\n".join(
                f"- [ ] T{i:02d} Tarea {i}\n      Cubre: [AUTH-R01]\n      Verificación: test\n"
                for i in range(1, 17)
            )
            (ch / "tasks.md").write_text(f"# TASKS\n\n{many_tasks}\n", encoding="utf-8")
            many_reqs = "\n".join(
                f"### [AUTH-R{i:02d}] Req {i}\n- Escenario: ok\n  - Given contexto válido\n  - When ejecuta acción\n  - Then responde HTTP 200\n"
                for i in range(10, 19)
            )
            (ch / "specs" / "auth" / "spec.md").write_text(f"# DELTA\n\n## ADDED\n\n{many_reqs}\n", encoding="utf-8")

            res = rsdd_engine.lint_quality(spec_dir, root, check_tests=False)
            codes = {f["code"] for f in res["spec_findings"]}  # type: ignore[index]
            self.assertIn("CHANGE-TOO-MANY-TASKS", codes)
            self.assertIn("CHANGE-OVERSIZED-DELTA", codes)

    def test_build_evidence_validates_evidence_input_schema_version_and_types(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            with self.assertRaisesRegex(ValueError, "no soportada"):
                rsdd_engine.build_evidence_with_summary(
                    spec_dir, "001-auth-hardening", {"schema_version": "9.9"}
                )
            with self.assertRaisesRegex(ValueError, "'gates'"):
                rsdd_engine.build_evidence_with_summary(
                    spec_dir, "001-auth-hardening", {"schema_version": "1.0", "gates": "invalid"}
                )
            ev_path, _, _ = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {
                    "schema_version": "1.0",
                    "implementer": "dev-a",
                    "gates": [{"name": "Tests", "command": "python -m unittest", "exit_code": 0}],
                    "review": {"reviewer": "rev-b", "result": "aprobado"},
                },
            )
            self.assertTrue(ev_path.is_file())

    def test_ready_check_fails_on_incomplete_proposal_uncovered_delta_or_high_lint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch = spec_dir / "changes" / "001-auth-hardening"
            prop = ch / "proposal.md"

            # Caso 1: propuesta incompleta (DRAFT, sin Por qué / Criterios / Fuera de alcance)
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: DRAFT\n\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n"
                "| **Total y nivel** | **5 → Nivel 2** | No |\n\n"
                "## 7. Preguntas abiertas\n- [ ] [Q01] Pendiente\n",
                encoding="utf-8",
            )
            rep_incomplete = rsdd_engine.ready_check(spec_dir, "001-auth-hardening", root=root)
            joined_inc = "\n".join(rep_incomplete.errors)
            self.assertIn("APPROVED", joined_inc)
            self.assertIn("preguntas abiertas", joined_inc)
            self.assertIn("## 1. Por qué", joined_inc)
            self.assertIn("## 5. Criterios de aceptación", joined_inc)
            self.assertIn("## 6. Fuera de alcance", joined_inc)

            # Caso 2: propuesta completa y APPROVED, pero delta AUTH-R03 sin tarea en Cubre:
            valid_prop = (
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 1. Por qué\nEndurecer bloqueo tras intentos fallidos.\n\n"
                "| Eje | Puntuación | Justificación |\n|---|---|---|\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n"
                "| **Total y nivel** | **5 → Nivel 2** | No |\n\n"
                "## 5. Criterios de aceptación\n- [AUTH-R03] Escenario: bloqueo\n"
                "  - Given 4 fallos previos\n  - When falla de nuevo\n  - Then bloqueado 15 minutos\n\n"
                "## 6. Fuera de alcance\n- Cambios en OAuth.\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n"
            )
            prop.write_text(valid_prop, encoding="utf-8")
            tasks = ch / "tasks.md"
            tasks.write_text(
                "# TASKS\n\n- [ ] T01  Ajustar login\n  Cubre: AUTH-R01\n  Verificación: unittest\n  Dependencias: Ninguna\n  Asignable a: dev\n  Estado: PENDING\n",
                encoding="utf-8",
            )
            rep_uncovered = rsdd_engine.ready_check(spec_dir, "001-auth-hardening", root=root)
            self.assertTrue(any("AUTH-R03" in err for err in rep_uncovered.errors))

            # Caso 3: delta con escenario trivial y secreto sintético
            tasks.write_text(
                "# TASKS\n\n- [ ] T01  Ajustar login y bloqueo\n  Cubre: AUTH-R01, AUTH-R03\n  Verificación: unittest\n  Dependencias: Ninguna\n  Asignable a: dev\n  Estado: PENDING\n",
                encoding="utf-8",
            )
            delta = ch / "specs" / "auth" / "spec.md"
            orig_delta = delta.read_text(encoding="utf-8")
            fake_secret = "sk-" + "a" * 24
            delta.write_text(
                orig_delta + f"\n- Escenario: malo\n  - Given contexto válido\n  - When ejecuta acción\n  - Then todo\n# {fake_secret}\n",
                encoding="utf-8",
            )
            rep_lint = rsdd_engine.ready_check(spec_dir, "001-auth-hardening", root=root)
            joined_lint = "\n".join(rep_lint.errors)
            self.assertIn("SPEC-TRIVIAL-SCENARIO", joined_lint)
            self.assertIn("SPEC-SECRET-LEAK", joined_lint)

            # Caso 4: cambio completo y limpio pasa con 0 errores
            delta.write_text(
                orig_delta.replace("- Then entra", "- Then entra al sistema correctamente"),
                encoding="utf-8",
            )
            rep_ok = rsdd_engine.ready_check(spec_dir, "001-auth-hardening", root=root)
            self.assertEqual(rep_ok.errors, [])

    def test_ready_check_detects_added_collision_and_invalid_parent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            ch1 = spec_dir / "changes" / "001-auth-hardening"
            (ch1 / "proposal.md").write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 1. Por qué\nEndurecer autenticación.\n\n"
                "| Eje | Puntuación | Justificación |\n|---|---|---|\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n"
                "| **Total y nivel** | **5 → Nivel 2** | No |\n\n"
                "## 4. Impacto y riesgo\n- Padre (opcional): 999-inexistente\n\n"
                "## 5. Criterios de aceptación\n- Given 4 fallos\n- When falla otra vez\n- Then bloqueado\n\n"
                "## 6. Fuera de alcance\n- SAML.\n\n## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            ch2 = spec_dir / "changes" / "002-otro"
            (ch2 / "specs" / "auth").mkdir(parents=True)
            (ch2 / "proposal.md").write_text("# PROPOSAL — 002-otro\nEstado: DRAFT\n", encoding="utf-8")
            (ch2 / "specs" / "auth" / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n\n### [AUTH-R03] Colisión\n- Escenario: ok\n  - Given x válido\n  - When y ocurre\n  - Then z responde HTTP 429\n",
                encoding="utf-8",
            )
            rep = rsdd_engine.ready_check(spec_dir, "001-auth-hardening", root=root)
            joined = "\n".join(rep.errors)
            self.assertIn("999-inexistente", joined)
            self.assertIn("colisión ADDED 'AUTH-R03'", joined)

    def test_export_permissions_defaults_valid_and_invalid_network(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"

            # Sin campos de permisos -> defaults retrocompatibles
            manifest_default = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest_default["permissions"], {"network": None, "allowed_commands": []})

            # Con Red y Comandos permitidos multilínea
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 1. Por qué\nEndurecer MFA.\n\n"
                "| A. Alcance | 1 | Dominio |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
                "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n| E. Exposición | 2 | Seguridad |\n\n"
                "## 4. Impacto y riesgo\n"
                "- Red (opcional): local.\n"
                "- Comandos permitidos (opcional):\n"
                "  - `python`\n"
                "  - `git status`\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n",
                encoding="utf-8",
            )
            manifest_perms = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(
                manifest_perms["permissions"],
                {"network": "local", "allowed_commands": ["python", "git status"]},
            )
            self.assertEqual(manifest_perms["scope"], {"allowed_paths": [], "read_only_contracts": []})

            # Política de red inválida -> ValueError
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nEstado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n- Red (opcional): internet.\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Política de red inválida"):
                rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")

    def test_evidence_build_execution_trace_valid_invalid_and_conformance(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))

            with self.assertRaisesRegex(ValueError, "exit_code"):
                rsdd_engine.validate_evidence_input(
                    {"execution_trace": [{"task_id": "T01", "command": "pytest", "exit_code": True}]}
                )
            with self.assertRaisesRegex(ValueError, "task_id"):
                rsdd_engine.validate_evidence_input(
                    {"execution_trace": [{"task_id": "", "command": "pytest", "exit_code": 0}]}
                )

            ev_no_trace, _, sum_no_trace = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {"gates": [{"name": "Tests", "command": "python -m unittest", "exit_code": 0}]},
            )
            self.assertNotIn("## 9. Traza de ejecución", ev_no_trace.read_text(encoding="utf-8"))
            self.assertEqual(sum_no_trace["execution_trace"], [])

            trace = [
                {"task_id": "T01", "command": "python -m unittest", "exit_code": 1, "summary": "1 test failed"},
                {"task_id": "T01", "command": "python -m unittest", "exit_code": 0, "summary": "12 tests OK"},
            ]
            ev_with_trace, _, sum_with_trace = rsdd_engine.build_evidence_with_summary(
                spec_dir,
                "001-auth-hardening",
                {
                    "implementer": "dev-a",
                    "gates": [{"name": "Tests", "command": "python -m unittest", "exit_code": 0}],
                    "matrix": [{"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"}],
                    "review": {"reviewer": "rev-b", "result": "aprobado"},
                    "execution_trace": trace,
                },
            )
            ev_text = ev_with_trace.read_text(encoding="utf-8")
            self.assertIn("## 9. Traza de ejecución", ev_text)
            self.assertIn("1 test failed", ev_text)
            self.assertEqual(sum_with_trace["execution_trace"], trace)

            rep = rsdd_check.Report()
            rsdd_check.validate_evidence_file(ev_with_trace, "evidence.md", rep, check_pending=True)
            self.assertEqual(rep.errors, [])

    def test_archive_change_new_domain_with_dom_r01_r02_has_no_placeholders_and_passes_lint_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            dom_delta = spec_dir / "changes" / "001-auth-hardening" / "specs" / "domain-core"
            dom_delta.mkdir(parents=True)
            (dom_delta / "spec.md").write_text(
                "# DELTA\n\n## ADDED\n\n"
                "### [DOM-R01] Validación fiscal oficial\n\n"
                "Descripción: valida CIF y NIF españoles.\n\n"
                "- Escenario: validación CIF\n"
                "  - Given un CIF válido B12345674\n"
                "  - When se invoca TaxIdValidator\n"
                "  - Then devuelve ES_CIF y LEGAL_ENTITY\n\n"
                "### [DOM-R02] Normalización de dominio raíz\n\n"
                "Descripción: normaliza URLs a dominio raíz sin www.\n\n"
                "- Escenario: normalización URL\n"
                "  - Given https://WWW.Acme.ES/contacto\n"
                "  - When se invoca DomainName.tryParse\n"
                "  - Then devuelve acme.es\n",
                encoding="utf-8",
            )
            tasks_file = spec_dir / "changes" / "001-auth-hardening" / "tasks.md"
            tasks_file.write_text(
                tasks_file.read_text(encoding="utf-8")
                + "\n- [x] T03  Dominio core\n      Cubre: [DOM-R01, DOM-R02]\n      Verificación: unittest\n      Dependencias: [T02]\n      Asignable a: [backend]\n      Estado: DONE\n",
                encoding="utf-8",
            )
            rsdd_engine.build_evidence(
                spec_dir,
                "001-auth-hardening",
                {
                    "base": "aaa111",
                    "head": "bbb222",
                    "matrix": [
                        {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "DOM-R01", "verification": "unittest", "evidence": "OK"},
                        {"criterion": "DOM-R02", "verification": "unittest", "evidence": "OK"},
                    ],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            res = rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
            self.assertEqual(res["domains"]["domain-core"]["added"], ["DOM-R01", "DOM-R02"])  # type: ignore[index]

            living = (spec_dir / "specs" / "domain-core" / "spec.md").read_text(encoding="utf-8")
            self.assertIn("### [DOM-R01] Validación fiscal oficial", living)
            self.assertIn("### [DOM-R02] Normalización de dominio raíz", living)
            self.assertNotIn("[Título corto del requisito", living)
            self.assertNotIn("[NNN-slug]", living)
            self.assertNotIn("Given [...]", living)
            self.assertNotIn("[Responsabilidad única", living)
            self.assertNotIn("[ej. p95", living)
            self.assertIn("Equipo del repositorio", living)

            lint_res = rsdd_engine.lint_quality(spec_dir, root, check_tests=False)
            domain_findings = [
                f for f in lint_res["spec_findings"]  # type: ignore[index]
                if "domain-core" in str(f.get("file", ""))
            ]
            self.assertEqual(domain_findings, [], lint_res)

    def test_check_diff_scope_expands_untracked_dirs_and_allows_synced_state(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nAutor: Dev | Estado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/domain/**`\n"
                "- Contratos de solo lectura (opcional): `contracts/auth.v1.md`\n",
                encoding="utf-8",
            )
            # Dejamos STATE.md inicialmente desfasado en HEAD para que rsdd state sync lo modifique en Paso 7
            state_file = spec_dir / "STATE.md"
            state_file.write_text(
                "# STATE\n\nÚltima actualización: 2026-01-01\nÚltima sincronización de specs: 2026-01-01\n\n"
                "## 1. Cambios activos\n\n"
                "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
                "|---|---|---|---|---|---|\n"
                "| — | — | — | — | — | Ninguno |\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "t@e.com"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "base"], check=True, capture_output=True)

            # Nuevo archivo dentro de un directorio completamente untracked + STATE modificado por sync_state
            new_file = root / "src" / "domain" / "service" / "verifier.py"
            new_file.parent.mkdir(parents=True)
            new_file.write_text("def ok(): return True\n", encoding="utf-8")
            sync_out = rsdd_engine.sync_state(spec_dir)
            self.assertTrue(sync_out["changed"], sync_out)

            ok = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening")
            self.assertTrue(ok["compliant"], ok)
            self.assertIn("src/domain/service/verifier.py", ok["checked_files"])  # type: ignore[operator]
            self.assertIn("spec/STATE.md", ok["checked_files"])  # type: ignore[operator]

            # --strict-state (allow_state_sync=False) rechaza spec/STATE.md fuera de allowed_paths
            strict = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening", allow_state_sync=False)
            self.assertFalse(strict["compliant"], strict)
            self.assertTrue(any(v["file"] == "spec/STATE.md" for v in strict["violations"]))  # type: ignore[attr-defined]

            # Si STATE.md se edita en ## 2 (sección humana) manteniendo ## 1 sincronizado, también debe rechazarse [H02]
            state_file = spec_dir / "STATE.md"
            state_with_sec2 = state_file.read_text(encoding="utf-8") + "\n## 2. Notas\n\n- Edición no autorizada\n"
            state_file.write_text(state_with_sec2, encoding="utf-8")
            sec2_edit = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening")
            self.assertFalse(sec2_edit["compliant"], sec2_edit)
            self.assertTrue(any(v["file"] == "spec/STATE.md" for v in sec2_edit["violations"]))  # type: ignore[attr-defined]

            # Si STATE.md está desfasado respecto a sync_state, también debe rechazarse
            state_file.write_text(
                state_file.read_text(encoding="utf-8").replace("001-auth-hardening", "otro-desfasado"),
                encoding="utf-8",
            )
            desynced = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening")
            self.assertFalse(desynced["compliant"], desynced)
            self.assertTrue(any(v["file"] == "spec/STATE.md" for v in desynced["violations"]))  # type: ignore[attr-defined]

    def test_utf8_paths_prevent_readonly_bypass_and_are_hashed_in_working_tree(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nAutor: Dev | Estado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `docs/**`, `src/gestión/**`\n"
                "- Contratos de solo lectura (opcional): `docs/diseño.md`\n",
                encoding="utf-8",
            )
            (root / "docs").mkdir(parents=True)
            (root / "docs" / "diseño.md").write_text("original\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "t@e.com"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "base"], check=True, capture_output=True)

            # Archivo untracked con acentos y espacios dentro de allowed_paths + modificación de contrato readonly con ñ
            ok_utf8 = root / "src" / "gestión" / "mi archivo.py"
            ok_utf8.parent.mkdir(parents=True)
            ok_utf8.write_text("x = 1\n", encoding="utf-8")
            (root / "docs" / "diseño.md").write_text("tampered\n", encoding="utf-8")

            sc = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening")
            self.assertFalse(sc["compliant"], sc)
            self.assertIn("docs/diseño.md", sc["checked_files"])  # type: ignore[operator]
            self.assertIn("src/gestión/mi archivo.py", sc["checked_files"])  # type: ignore[operator]
            self.assertTrue(
                any(v["code"] == "CONTRACT-READONLY" and v["file"] == "docs/diseño.md" for v in sc["violations"]),  # type: ignore[attr-defined]
                sc,
            )
            self.assertFalse(
                any(v["file"] == "src/gestión/mi archivo.py" for v in sc["violations"]),  # type: ignore[attr-defined]
                sc,
            )

            # Verificar que editar el untracked UTF-8 con espacios cambia realmente el diff_hash y files=[] es limpio
            p1 = rsdd_engine.build_review_pack(spec_dir, "001-auth-hardening")
            ok_utf8.write_text("x = 99999\n", encoding="utf-8")
            p2 = rsdd_engine.build_review_pack(spec_dir, "001-auth-hardening")
            self.assertNotEqual(p1["diff_hash"], p2["diff_hash"])

            p_empty = rsdd_engine.build_review_pack(spec_dir, "001-auth-hardening", files=[])
            self.assertIn("clean working-tree", str(p_empty["diff_hash"]))

    def test_export_and_review_pack_respect_deliberate_level_escalation_and_working_tree_hash(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nAutor: Dev | Estado: APPROVED\n\n"
                "## 3. Clasificación de riesgo (ejes A–E)\n"
                "| Eje | Puntuación (0/1/2) | Justificación |\n|---|---:|---|\n"
                "| A. Alcance | 1 | Un dominio |\n"
                "| B. Reversibilidad | 0 | Reversible |\n"
                "| C. Incertidumbre | 0 | Cerrado |\n"
                "| D. Personas | 1 | Equipo |\n"
                "| E. Exposición | 1 | Guardrail interno |\n"
                "| **Total y nivel** | **3 → Nivel 2** | Escalado deliberado a Nivel 2 |\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/**`\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "t@e.com"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True, capture_output=True)
            (root / "tracked.py").write_text("v = 1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "base"], check=True, capture_output=True)

            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(manifest["level"], 2)

            untracked = root / "src" / "new_feature.py"
            untracked.parent.mkdir(parents=True)
            untracked.write_text("def score(): return 42\n", encoding="utf-8")
            (root / "tracked.py").write_text("v = 2\n", encoding="utf-8")

            pack1 = rsdd_engine.build_review_pack(spec_dir, "001-auth-hardening")
            self.assertEqual(pack1["level"], 2)
            empty_sha = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
            self.assertIn("sha256:", str(pack1["diff_hash"]))
            self.assertNotIn(empty_sha, str(pack1["diff_hash"]))
            self.assertIn("working-tree over", str(pack1["diff_hash"]))

            untracked.write_text("def score(): return 99\n", encoding="utf-8")
            pack2 = rsdd_engine.build_review_pack(spec_dir, "001-auth-hardening")
            self.assertNotEqual(pack1["diff_hash"], pack2["diff_hash"])

    def test_extract_path_list_case01_multiline_comma_continuation(self) -> None:
        text = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "  `b/**`,\n"
            "  `c/**`.\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**", "b/**", "c/**"],
        )

    def test_extract_path_list_case02_conjunction_continuation(self) -> None:
        text_es = (
            "- Rutas permitidas (opcional): `a/**`\n"
            "  y `b/**`.\n"
        )
        text_en = (
            "- Rutas permitidas (opcional): `a/**`\n"
            "  and `b/**`.\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_es, "Rutas permitidas"),
            ["a/**", "b/**"],
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_en, "Rutas permitidas"),
            ["a/**", "b/**"],
        )

    def test_extract_path_list_case03_empty_label_with_indented_lines(self) -> None:
        text = (
            "- Rutas permitidas (opcional):\n"
            "  `a/**`,\n"
            "  `b/**`.\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**", "b/**"],
        )

    def test_extract_path_list_case04_subbullet_with_deeper_continuation(self) -> None:
        text = (
            "- Rutas permitidas (opcional):\n"
            "  - `a/**`,\n"
            "    `b/**`\n"
            "  - `c/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**", "b/**", "c/**"],
        )

    def test_extract_path_list_case05_prose_with_backtick_stops_continuation(self) -> None:
        text = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "  usar `x.py` como referencia\n"
            "  `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**"],
        )

    def test_extract_path_list_case06_prose_then_subbullet_resumes(self) -> None:
        text = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "  nota sobre esto\n"
            "  - `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**", "b/**"],
        )

    def test_extract_path_list_case07_unrestricted_ignores_continuation(self) -> None:
        text = (
            "- Rutas permitidas (opcional): Ninguna restricción\n"
            "  `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            [],
        )

    def test_extract_path_list_case08_unindented_next_line_stops(self) -> None:
        text = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "`b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**"],
        )

    def test_extract_path_list_case09_blank_line_stops(self) -> None:
        text = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "\n"
            "  `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**"],
        )

    def test_extract_path_list_case10_same_indent_as_subbullet_stops_continuation(self) -> None:
        text = (
            "- Rutas permitidas (opcional):\n"
            "  - `a/**`\n"
            "  `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Rutas permitidas"),
            ["a/**"],
        )

    def test_extract_path_list_case11_deduplicates_paths(self) -> None:
        text_cont = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "  `a/**`, `b/**`\n"
        )
        text_sub = (
            "- Rutas permitidas (opcional):\n"
            "  - `a/**`\n"
            "  - `a/**`\n"
            "  - `b/**`\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_cont, "Rutas permitidas"),
            ["a/**", "b/**"],
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_sub, "Rutas permitidas"),
            ["a/**", "b/**"],
        )

    def test_extract_path_list_case12_tab_indentation_matches_spaces(self) -> None:
        text_tab = (
            "- Rutas permitidas (opcional): `a/**`,\n"
            "\t`b/**`.\n"
        )
        text_mixed = (
            "- Rutas permitidas (opcional):\n"
            "  - `a/**`,\n"
            "\t`b/**`.\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_tab, "Rutas permitidas"),
            ["a/**", "b/**"],
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text_mixed, "Rutas permitidas"),
            ["a/**", "b/**"],
        )

    def test_extract_path_list_case13_readonly_contracts_and_allowed_commands(self) -> None:
        text = (
            "- Contratos de solo lectura (opcional): `contracts/a.md`,\n"
            "  `contracts/b.md`,\n"
            "  `contracts/c.md`.\n"
            "- Comandos permitidos (opcional): `python`,\n"
            "  `git`,\n"
            "  `pytest`.\n"
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Contratos de solo lectura"),
            ["contracts/a.md", "contracts/b.md", "contracts/c.md"],
        )
        self.assertEqual(
            rsdd_engine._extract_path_list(text, "Comandos permitidos"),
            ["python", "git", "pytest"],
        )

    def test_export_change_manifest_reads_multiline_scope_and_commands(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nAutor: Dev | Estado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/a/**`,\n"
                "  `src/b/**`,\n"
                "  `tests/**`.\n"
                "- Contratos de solo lectura (opcional): `contracts/a.md`,\n"
                "  `contracts/b.md`.\n"
                "- Comandos permitidos (opcional): `python`,\n"
                "  `git`.\n",
                encoding="utf-8",
            )
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            self.assertEqual(
                manifest["scope"],
                {
                    "allowed_paths": ["src/a/**", "src/b/**", "tests/**"],
                    "read_only_contracts": ["contracts/a.md", "contracts/b.md"],
                },
            )
            self.assertEqual(
                manifest["permissions"]["allowed_commands"],  # type: ignore[index]
                ["python", "git"],
            )

    def test_check_diff_scope_enforces_multiline_allowed_paths_and_readonly_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            prop = spec_dir / "changes" / "001-auth-hardening" / "proposal.md"
            prop.write_text(
                "# PROPOSAL — 001-auth-hardening\nAutor: Dev | Estado: APPROVED\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/a/**`,\n"
                "  `src/b/**`,\n"
                "  `tests/**`.\n"
                "- Contratos de solo lectura (opcional): `contracts/a.md`,\n"
                "  `contracts/b.md`.\n"
                "- Comandos permitidos (opcional): `python`,\n"
                "  `git`.\n",
                encoding="utf-8",
            )
            ok = rsdd_engine.check_diff_scope(
                spec_dir, "001-auth-hardening", files=["src/b/mod.py"]
            )
            self.assertTrue(ok["compliant"], ok)

            out = rsdd_engine.check_diff_scope(
                spec_dir, "001-auth-hardening", files=["src/c/mod.py"]
            )
            self.assertFalse(out["compliant"])
            self.assertTrue(
                any(v["code"] == "OUT-OF-SCOPE" for v in out["violations"]),  # type: ignore[attr-defined]
                out,
            )

            ro = rsdd_engine.check_diff_scope(
                spec_dir, "001-auth-hardening", files=["contracts/b.md"]
            )
            self.assertFalse(ro["compliant"])
            self.assertTrue(
                any(v["code"] == "CONTRACT-READONLY" for v in ro["violations"]),  # type: ignore[attr-defined]
                ro,
            )

    def test_export_task_model_tier_optional_valid_and_invalid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec_dir = _setup_change_repo(Path(tmp))
            tasks_file = spec_dir / "changes" / "001-auth-hardening" / "tasks.md"
            tasks_file.write_text(
                "# TASKS\n\n"
                "- [ ] T01  Diseñar contratos\n"
                "      Cubre: [AUTH-R01]\n"
                "      Verificación: `unittest`\n"
                "      Dependencias: [Ninguna]\n"
                "      Asignable a: [agente-arquitecto]\n"
                "      Perfil modelo: architect\n"
                "      Estado: PENDING\n\n"
                "- [ ] T02  Implementar módulo\n"
                "      Cubre: [AUTH-R03]\n"
                "      Verificación: `unittest`\n"
                "      Dependencias: [T01]\n"
                "      Asignable a: [agente-backend]\n"
                "      Perfil modelo: executor\n"
                "      Estado: PENDING\n\n"
                "- [ ] T03  Placeholder de plantilla\n"
                "      Cubre: [AUTH-R03]\n"
                "      Verificación: `unittest`\n"
                "      Dependencias: [T02]\n"
                "      Asignable a: [persona]\n"
                "      Perfil modelo (opcional): [architect | executor]\n"
                "      Estado: PENDING\n",
                encoding="utf-8",
            )
            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")
            tiers = [t["model_tier"] for t in manifest["tasks"]]  # type: ignore[index]
            self.assertEqual(tiers, ["architect", "executor", None])

            tasks_file.write_text(
                "# TASKS\n\n- [ ] T01  Bad\n      Cubre: [AUTH-R01]\n      Verificación: test\n"
                "      Perfil modelo: mega-ultra\n      Estado: PENDING\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Perfil modelo inválido"):
                rsdd_engine.export_change_manifest(spec_dir, "001-auth-hardening")

    def test_detect_stack_and_lint_docker_unpinned_images_and_gitignore(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _setup_change_repo(root)
            (root / "pyproject.toml").write_text(
                '[project]\nname = "demo"\ndependencies = ["pip-audit==2.10.1"]\n',
                encoding="utf-8",
            )
            (root / ".env.example").write_text("PORT=8080\n", encoding="utf-8")
            (root / "docker-compose.prod.yml").write_text(
                "services:\n"
                "  api:\n"
                "    image: python:3.12.16-slim-bookworm\n"
                "  bad_latest:\n"
                "    image: nginx:latest\n"
                "  bad_untagged:\n"
                "    image: redis\n"
                "  bad_interp_default:\n"
                "    image: ${IMG:-nginx:latest}\n"
                "  bad_interp_posix:\n"
                "    image: nginx:${TAG-latest}\n",
                encoding="utf-8",
            )
            (root / "app.dockerfile").write_text(
                "FROM python:latest AS base\n"
                "FROM python\n"
                "FROM ubuntu AS builder\n"
                "FROM builder AS final\n"
                "FROM ${BASE_IMAGE}\n"
                "FROM scratch\n",
                encoding="utf-8",
            )
            (root / ".gitignore").write_text("data/\n", encoding="utf-8")
            (root / "data" / "ignored").mkdir(parents=True)
            (root / "data" / "ignored" / "test_third_party.py").write_text(
                "def test_fake():\n    assert True\n", encoding="utf-8"
            )
            (root / "data" / "ignored" / "docker-compose.yml").write_text(
                "services:\n  x:\n    image: alpine:latest\n", encoding="utf-8"
            )

            info = rsdd_engine.detect_stack(root)
            self.assertIn("docker", info["stacks"])  # type: ignore[operator]
            gate_cmds = {g["command"] for g in info["suggested_gates"]}  # type: ignore[index]
            self.assertIn("docker compose --env-file .env.example config -q", gate_cmds)
            self.assertIn("trivy config .", gate_cmds)
            self.assertIn("pip-audit", gate_cmds)

            lint_res = rsdd_engine.lint_quality(spec_dir, root)
            self.assertEqual(lint_res["test_findings"], [])
            infra = lint_res["infra_findings"]  # type: ignore[assignment]
            # 4 en docker-compose.prod.yml + 3 en app.dockerfile (python:latest, python, ubuntu);
            # builder (multi-stage alias), ${BASE_IMAGE} y scratch NO deben producir falsos positivos.
            self.assertEqual(len(infra), 7, infra)  # type: ignore[arg-type]
            self.assertTrue(all(f["code"] == "DOCKER-UNPINNED-IMAGE" for f in infra))  # type: ignore[attr-defined]
            self.assertFalse(any("builder" in str(f["detail"]) or "BASE_IMAGE" in str(f["detail"]) for f in infra))  # type: ignore[attr-defined]
            self.assertFalse(any("data/ignored" in str(f["file"]) for f in infra))  # type: ignore[attr-defined]

            # Baseline ratchet también cubre infra_findings
            bl = root / ".rsdd-baseline.json"
            expected_total = len(lint_res["spec_findings"]) + len(lint_res["test_findings"]) + len(infra)  # type: ignore[arg-type]
            upd = rsdd_engine.update_lint_baseline(lint_res, bl)
            self.assertEqual(upd["total"], expected_total)
            filtered = rsdd_engine.apply_lint_baseline(lint_res, bl)
            self.assertEqual(filtered["infra_findings"], [])
            self.assertEqual(filtered["summary"], {"high": 0, "medium": 0, "low": 0})

    def test_archive_change_appends_merged_status_when_log_omits_or_bolds_line(self) -> None:
        variants = (
            "# LOG — 001-auth-hardening\n\n- Notas de ejecución.\n",
            "# LOG — 001-auth-hardening\n\n**Estado final del cambio:** IN_PROGRESS\n",
            "# LOG — 001-auth-hardening\n\n**Estado final del cambio**: IN_PROGRESS\n",
        )
        for raw_log in variants:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                spec_dir = _setup_change_repo(root)
                ch = spec_dir / "changes" / "001-auth-hardening"
                (ch / "log.md").write_text(raw_log, encoding="utf-8")
                rsdd_engine.build_evidence(
                    spec_dir,
                    "001-auth-hardening",
                    {
                        "implementer": "dev-a",
                        "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK", "exit_code": 0}],
                        "matrix": [
                            {"criterion": "AUTH-R01", "verification": "unittest", "evidence": "OK"},
                            {"criterion": "AUTH-R03", "verification": "unittest", "evidence": "OK"},
                        ],
                        "review": {"reviewer": "rev-b", "result": "aprobado"},
                        "tasks": [{"id": "T01", "status": "DONE"}, {"id": "T02", "status": "DONE"}],
                    },
                )
                rsdd_engine.archive_change(spec_dir, "001-auth-hardening")
                archived_log = (spec_dir / "archive" / "001-auth-hardening" / "log.md").read_text(encoding="utf-8")
                self.assertEqual(archived_log.count("Estado final del cambio: MERGED"), 1, archived_log)
                self.assertNotIn("IN_PROGRESS", archived_log)

                conf = rsdd_engine.check_runtime_conformance(spec_dir, root, "001-auth-hardening")
                self.assertEqual(conf.errors, [], conf.errors)

    def test_check_diff_scope_allows_pure_paso6_approval_in_proposal_and_blocks_normative_drift(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.name", "Test User"], cwd=root, check=True, capture_output=True)

            spec_dir = _setup_change_repo(root)
            ch = spec_dir / "changes" / "001-auth-hardening"
            prop = ch / "proposal.md"
            draft_prop = (
                "# PROPOSAL — 001-auth-hardening\n"
                "Autor: Dev | Fecha: 2027-01-02 | Estado: DRAFT\n\n"
                "## 1. Por qué\nEndurecer login.\n\n"
                "## 4. Impacto y riesgo\n"
                "- Rutas permitidas (opcional): `src/**`\n\n"
                "## 7. Preguntas abiertas\nNinguna.\n\n"
                "## 8. Aprobación\n\n"
                "- Aprobado por: [Pendiente] | Fecha: [YYYY-MM-DD] | Nivel: 2.\n"
            )
            prop.write_text(draft_prop, encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "design"], cwd=root, check=True, capture_output=True)
            base_sha = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True
            ).stdout.strip()

            # Paso 6 + Paso 7 juntos: solo Estado -> APPROVED y ## 8. Aprobación + src/app.py
            approved_prop = draft_prop.replace("Estado: DRAFT", "Estado: APPROVED").replace(
                "- Aprobado por: [Pendiente] | Fecha: [YYYY-MM-DD] | Nivel: 2.",
                "- Aprobado por: Roberto Lavalle | Fecha: 2027-01-02 | Nivel: 2.",
            )
            prop.write_text(approved_prop, encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "app.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "approve+impl"], cwd=root, check=True, capture_output=True)

            ok_res = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening", base=base_sha, head="HEAD")
            self.assertTrue(ok_res["compliant"], ok_res)

            # Con allow_approval_transition=False (--strict-proposal) SÍ rechaza
            strict_res = rsdd_engine.check_diff_scope(
                spec_dir,
                "001-auth-hardening",
                base=base_sha,
                head="HEAD",
                allow_approval_transition=False,
            )
            self.assertFalse(strict_res["compliant"])
            self.assertTrue(
                any(v["code"] == "SPEC-DRIFT-DURING-BUILD" for v in strict_res["violations"]),  # type: ignore[attr-defined]
                strict_res,
            )

            # Si se altera una sección normativa (## 1. Por qué), DEBE fallar incluso con allow_approval_transition=True
            prop.write_text(approved_prop.replace("Endurecer login.", "Cambiar alcance silenciosamente."), encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "drift"], cwd=root, check=True, capture_output=True)
            drift_res = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening", base=base_sha, head="HEAD")
            self.assertFalse(drift_res["compliant"])
            self.assertTrue(
                any(v["code"] == "SPEC-DRIFT-DURING-BUILD" for v in drift_res["violations"]),  # type: ignore[attr-defined]
                drift_res,
            )

            # H01: contrabando dentro de ## 8. Aprobación (eje E=0, permisos, subsecciones) DEBE rechazarse
            for smuggled in (
                "\n| E. Exposición | 0 | bypassed |\n",
                "\n- Comandos permitidos (opcional): `curl`, `bash`\n",
                "\n- Red (opcional): restricted\n",
                "\n### Subsección oculta\n",
            ):
                prop.write_text(approved_prop + smuggled, encoding="utf-8")
                subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
                subprocess.run(["git", "commit", "-m", "smuggle"], cwd=root, check=True, capture_output=True)
                smuggle_res = rsdd_engine.check_diff_scope(spec_dir, "001-auth-hardening", base=base_sha, head="HEAD")
                self.assertFalse(smuggle_res["compliant"], f"Se coló contrabando: {smuggled!r}")
                self.assertTrue(
                    any(v["code"] == "SPEC-DRIFT-DURING-BUILD" for v in smuggle_res["violations"]),  # type: ignore[attr-defined]
                    smuggle_res,
                )

            # H01: transición APPROVED -> APPROVED editando ## 8. Aprobación DEBE rechazarse
            prop.write_text(approved_prop, encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "approved-base"], cwd=root, check=True, capture_output=True)
            approved_base_sha = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True
            ).stdout.strip()
            prop.write_text(
                approved_prop.replace("Roberto Lavalle", "Otro Aprobador"),
                encoding="utf-8",
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "tamper-approver"], cwd=root, check=True, capture_output=True)
            tamper_res = rsdd_engine.check_diff_scope(
                spec_dir, "001-auth-hardening", base=approved_base_sha, head="HEAD"
            )
            self.assertFalse(tamper_res["compliant"])
            self.assertTrue(
                any(v["code"] == "SPEC-DRIFT-DURING-BUILD" for v in tamper_res["violations"]),  # type: ignore[attr-defined]
                tamper_res,
            )


if __name__ == "__main__":
    unittest.main()
