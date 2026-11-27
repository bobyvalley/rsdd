#!/usr/bin/env python3
"""Suite ejecutable de certificación R-SDD Runtime-Compliant (solo stdlib)."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

CONFORMANCE_DIR = Path(__file__).resolve().parent
REPO_ROOT = CONFORMANCE_DIR.parents[1]
CLI_DIR = REPO_ROOT / "packs" / "toolkit" / "cli"
SCRIPTS_DIR = REPO_ROOT / "scripts"

for path in (CLI_DIR, SCRIPTS_DIR):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

import rsdd  # noqa: E402
import rsdd_check  # noqa: E402
import rsdd_engine  # noqa: E402

LIVING_AUTH = """# SPEC VIVA — Dominio: Auth

Owner del dominio: Equipo Seguridad
Última sincronización: 2026-11-28 (cambio 000-init)

## 1. Propósito y fronteras

- Qué resuelve: autenticación de usuarios.

## 2. Requisitos funcionales y escenarios

### [AUTH-R01] Login básico

Descripción: valida credenciales.

- Escenario: login válido
  - Given usuario registrado
  - When envía credenciales válidas
  - Then accede al sistema

## 3. Reglas de negocio e invariantes

- [INV-01] Nunca guardar contraseñas en texto plano.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-init | 2026-11-28 | Alta inicial |
"""


def _bootstrap_runtime_repo(root: Path, *, pending_question: bool = False) -> Path:
    with redirect_stdout(io.StringIO()):
        rsdd.main(["init", "--target", str(root), "--profile", "standard"])
    spec_dir = root / "spec"
    (spec_dir / "specs" / "auth").mkdir(parents=True, exist_ok=True)
    (spec_dir / "specs" / "auth" / "spec.md").write_text(LIVING_AUTH, encoding="utf-8")
    (spec_dir / "STATE.md").write_text(
        "# STATE\n\n"
        "Última actualización: 2026-11-28\n"
        "Última sincronización de specs: 2026-11-28 (000-init)\n\n"
        "## 1. Cambios activos\n\n"
        "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |\n"
        "|---|---|---|---|---|---|\n"
        "| 001-lockout | N2 | auth | runtime | IN_PROGRESS | Cerrar |\n\n"
        "## 2. Última acción relevante\n\n"
        "- 2026-11-28: alta inicial.\n",
        encoding="utf-8",
    )

    with redirect_stdout(io.StringIO()):
        rsdd.main(["change", "new", "lockout", "--level", "2", "--domains", "auth", "--spec-dir", str(spec_dir)])

    change_dir = spec_dir / "changes" / "001-lockout"
    q_line = "- [ ] [Q01] ¿Duración? | Respuesta humana: [Pendiente]\n" if pending_question else "Ninguna.\n"
    (change_dir / "proposal.md").write_text(
        "# PROPOSAL — [001-lockout] Bloqueo temporal\n"
        "Autor: Runtime | Fecha: 2026-11-28 | Estado: APPROVED\n\n"
        "## 1. Por qué\nProteger frente a fuerza bruta.\n\n"
        "## 3. Clasificación\n"
        "| Eje | Puntuación | Justificación |\n|---|---|---|\n"
        "| A. Alcance | 1 | Dominio auth |\n| B. Reversibilidad | 1 | Esfuerzo |\n"
        "| C. Incertidumbre | 0 | Claro |\n| D. Personas | 1 | Equipo |\n"
        "| E. Exposición | 2 | Seguridad |\n"
        "| **Total y nivel** | **5 → Nivel 2** | Override: Sí |\n\n"
        "## 4. Impacto y riesgo\n"
        "- Rutas permitidas (opcional):\n  - `src/auth/**`\n  - `tests/auth/**`\n"
        "- Contratos de solo lectura (opcional):\n  - `contracts/README.md`\n\n"
        "## 5. Criterios de aceptación\n"
        "- [AUTH-R02] Escenario: bloqueo\n  - Given 4 fallos\n  - When falla otra vez\n  - Then bloqueado\n\n"
        "## 6. Fuera de alcance\n"
        "- Cambios en SSO.\n\n"
        f"## 7. Preguntas abiertas\n{q_line}",
        encoding="utf-8",
    )
    (change_dir / "design.md").write_text("# DESIGN — 001-lockout\n", encoding="utf-8")
    (change_dir / "specs" / "auth" / "spec.md").write_text(
        "# DELTA\n\n## ADDED\n### [AUTH-R02] Bloqueo temporal\n\n"
        "Descripción: bloquea tras 5 intentos.\n\n"
        "- Escenario: bloqueo\n  - Given 4 fallos\n  - When falla otra vez\n  - Then bloqueado\n",
        encoding="utf-8",
    )
    (change_dir / "tasks.md").write_text(
        "# TASKS\n\n"
        "- [ ] T01  Implementar bloqueo\n"
        "      Cubre: [AUTH-R02]\n"
        "      Verificación: unittest\n"
        "      Dependencias: [Ninguna]\n"
        "      Asignable a: [backend]\n"
        "      Estado: PENDING\n",
        encoding="utf-8",
    )
    return spec_dir


class RuntimeConformanceSuiteTests(unittest.TestCase):
    def test_compliant_end_to_end_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _bootstrap_runtime_repo(root)

            manifest = rsdd_engine.export_change_manifest(spec_dir, "001-lockout")
            self.assertEqual(manifest["schema_version"], "1.2")
            self.assertEqual(manifest["scope"]["allowed_paths"], ["src/auth/**", "tests/auth/**"])  # type: ignore[index]
            self.assertEqual(len(manifest["acceptance_criteria"]), 1)  # type: ignore[arg-type]

            results_file = root / "results.json"
            ev_json = root / "out" / "evidence.json"
            results_file.write_text(
                json.dumps(
                    {
                        "base": "111aaa",
                        "head": "222bbb",
                        "gates": [{"name": "Tests", "command": "python -m unittest", "result": "OK"}],
                        "matrix": [{"criterion": "AUTH-R02", "verification": "unittest", "evidence": "OK"}],
                        "tasks": [{"id": "T01", "status": "DONE"}],
                        "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                    }
                ),
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()):
                rc_ev = rsdd.main(
                    [
                        "evidence",
                        "build",
                        "001-lockout",
                        "--results",
                        str(results_file),
                        "--spec-dir",
                        str(spec_dir),
                        "--json-out",
                        str(ev_json),
                    ]
                )
            self.assertEqual(rc_ev, 0)
            self.assertEqual(json.loads(ev_json.read_text(encoding="utf-8"))["schema_version"], "1.3")

            rsdd_engine.archive_change(spec_dir, "001-lockout")
            with redirect_stdout(io.StringIO()):
                rc_conf = rsdd.main(["conformance", "--change", "001-lockout", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(rc_conf, 0)

            rep = rsdd_check.Report()
            rsdd_check.check_base(spec_dir, root, rep)
            rsdd_check.check_living_specs(spec_dir, rep)
            rsdd_check.check_changes(spec_dir, rep)
            rsdd_check.check_archive(spec_dir, rep)
            self.assertEqual(rep.errors, [], rep.errors)

    def test_rejects_open_questions_before_design(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _bootstrap_runtime_repo(root, pending_question=True)
            with redirect_stdout(io.StringIO()):
                rc_cc = rsdd.main(["change", "close-check", "001-lockout", "--spec-dir", str(spec_dir)])
            self.assertEqual(rc_cc, 1)

    def test_rejects_pending_tasks_on_close_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _bootstrap_runtime_repo(root)
            with redirect_stdout(io.StringIO()):
                rc_cc = rsdd.main(["change", "close-check", "001-lockout", "--spec-dir", str(spec_dir)])
            self.assertEqual(rc_cc, 1)

    def test_enforces_mandatory_rescaling_exit_code_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _bootstrap_runtime_repo(root)
            prop = spec_dir / "changes" / "001-lockout" / "proposal.md"
            prop.write_text(
                prop.read_text(encoding="utf-8")
                .replace("| E. Exposición | 2 | Seguridad |", "| E. Exposición | 1 | Usuarios |")
                .replace("**5 → Nivel 2** | Override: Sí", "**4 → Nivel 1** | Override: No"),
                encoding="utf-8",
            )
            results_file = root / "results.json"
            results_file.write_text(
                json.dumps({"observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2}}),
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc = rsdd.main(["evidence", "build", "001-lockout", "--results", str(results_file), "--spec-dir", str(spec_dir)])
            self.assertEqual(rc, 2)

    def test_detects_unmerged_delta_as_non_compliant(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec_dir = _bootstrap_runtime_repo(root)
            rsdd_engine.build_evidence(
                spec_dir,
                "001-lockout",
                {
                    "base": "111aaa",
                    "head": "222bbb",
                    "matrix": [{"criterion": "AUTH-R02", "verification": "unittest", "evidence": "OK"}],
                    "tasks": [{"id": "T01", "status": "DONE"}],
                    "observed_risk": {"a": 1, "b": 1, "c": 0, "d": 1, "e": 2},
                },
            )
            rsdd_engine.archive_change(spec_dir, "001-lockout")
            (spec_dir / "specs" / "auth" / "spec.md").write_text(LIVING_AUTH, encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                rc = rsdd.main(["conformance", "--change", "001-lockout", "--spec-dir", str(spec_dir), "--root", str(root)])
            self.assertEqual(rc, 1)


if __name__ == "__main__":
    unittest.main()
