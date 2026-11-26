#!/usr/bin/env python3
"""Validador determinista de estructura R-SDD.

Uso:
    python scripts/rsdd_check.py --spec-dir spec --strict
    python scripts/rsdd_check.py --spec-dir examples/minimal/spec

No usa dependencias externas. Comprueba la estructura minima, los requisitos,
los escenarios, las tareas, la evidencia, la sincronizacion y las preguntas abiertas.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_BASE = ("CONSTITUTION.md", "PROJECT.md", "STATE.md")
REQ_HEADING = re.compile(r"^###\s+\[([A-Z][A-Z0-9]*)-R(\d+)\]\s+\S", re.MULTILINE)
TASK_LINE = re.compile(r"^\s*-\s*\[[ xX]\]\s+T\d+\b", re.MULTILINE)
LEVEL_ROW = re.compile(r"Total y nivel.*?Nivel\s*([0-3])", re.IGNORECASE | re.DOTALL)
STATUS = re.compile(r"Estado:\s*([A-Z_]+)")
SYNC_DATE = re.compile(r"Última sincronización:\s*\d{4}-\d{2}-\d{2}\b")
TABLE_SEP = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$")
FENCED_CODE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]+`")
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IGNORED_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}
EVIDENCE_HEADINGS = (
    "Identidad del cambio",
    "Candidato congelado",
    "Puertas deterministas",
    "Matriz de aceptación",
    "Revisión independiente",
    "Decisiones y supuestos",
    "Riesgo observado",
    "Unificación",
)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def section(text: str, title: str) -> str | None:
    pattern = re.compile(
        r"^##[^\n]*" + re.escape(title) + r"[^\n]*\n(.*?)(?=^##|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    return match.group(1) if match else None


def has_markdown_table_rows(body: str | None) -> bool:
    if not body:
        return False
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    for idx, line in enumerate(lines):
        if TABLE_SEP.match(line) and idx > 0 and lines[idx - 1].startswith("|"):
            data_rows = [
                row
                for row in lines[idx + 1 :]
                if row.startswith("|") and not TABLE_SEP.match(row)
            ]
            return len(data_rows) > 0
    return False


def check_base(spec_dir: Path, root: Path, report: Report) -> None:
    for name in REQUIRED_BASE:
        if not (spec_dir / name).is_file():
            report.error(f"Falta {name} en {spec_dir}")

    state = spec_dir / "STATE.md"
    if state.is_file():
        state_text = read(state)
        if "Última actualización" not in state_text:
            report.error("STATE.md no contiene 'Última actualización'")
        if "Última sincronización de specs" not in state_text:
            report.error("STATE.md no contiene 'Última sincronización de specs'")

    if not (root / "AGENTS.md").is_file():
        report.warn("No existe AGENTS.md en la raíz del proyecto")

    if not (spec_dir / "GLOSSARY.md").is_file():
        report.warn("No existe GLOSSARY.md (recomendado en Nivel 1+)")


def check_living_specs(spec_dir: Path, report: Report) -> None:
    specs_dir = spec_dir / "specs"
    if not specs_dir.is_dir():
        report.error("No existe spec/specs/")
        return

    domain_specs = sorted(
        p for p in specs_dir.glob("*/spec.md") if p.parent.name != "_template"
    )
    if not domain_specs:
        report.warn("No hay specs vivas en spec/specs/*/spec.md")
        return

    for path in domain_specs:
        text = read(path)
        if not SYNC_DATE.search(text):
            report.error(
                f"{path}: falta 'Última sincronización: YYYY-MM-DD'"
            )
        requirements = REQ_HEADING.findall(text)
        if not requirements:
            report.error(
                f"{path}: no contiene requisitos con formato '### [DOM-R01] Titulo'"
            )
        for token in ("Given", "When", "Then"):
            if token not in text:
                report.error(f"{path}: falta '{token}' en algun escenario")
        if "Invariante" not in text and "INV-" not in text:
            report.warn(f"{path}: no se detectan invariantes")
        if "Historial" not in text:
            report.warn(f"{path}: no se detecta historial de cambios")


def check_proposal(change: Path, report: Report) -> None:
    proposal = change / "proposal.md"
    text = read(proposal)

    if "A. Alcance" not in text or "E. Exposición" not in text:
        report.error(f"{change.name}/proposal.md: falta la tabla de ejes A-E")
    if "Nivel" not in text:
        report.error(f"{change.name}/proposal.md: no declara el nivel")

    level_match = LEVEL_ROW.search(text)
    level = int(level_match.group(1)) if level_match else None

    status_match = STATUS.search(text)
    status = status_match.group(1) if status_match else None

    questions = section(text, "Preguntas abiertas")
    if status == "APPROVED":
        if questions is None:
            report.warn(
                f"{change.name}/proposal.md: APPROVED sin seccion de preguntas abiertas"
            )
        elif "[Pendiente]" in questions or re.search(r"-\s*\[ \]", questions):
            report.error(f"{change.name}/proposal.md: APPROVED con preguntas abiertas")

    if level is not None and level >= 2:
        if not (change / "design.md").is_file():
            report.error(f"{change.name}: Nivel {level} sin design.md")
        deltas = change / "specs"
        if not deltas.is_dir() or not any(deltas.glob("*/spec.md")):
            report.error(f"{change.name}: Nivel {level} sin deltas en specs/")


def check_tasks(change: Path, report: Report) -> None:
    tasks = change / "tasks.md"
    if not tasks.is_file():
        report.error(f"{change.name}: falta tasks.md")
        return

    text = read(tasks)
    task_count = len(TASK_LINE.findall(text))
    cubre = text.count("Cubre:")
    verifica = text.count("Verificación:")

    if task_count == 0:
        report.warn(f"{change.name}/tasks.md: no se detectan tareas 'T01...'")
        return
    if cubre < task_count:
        report.error(
            f"{change.name}/tasks.md: {task_count} tareas y solo {cubre} 'Cubre:'"
        )
    if verifica < task_count:
        report.error(
            f"{change.name}/tasks.md: {task_count} tareas y solo {verifica} 'Verificación:'"
        )


def validate_evidence_file(
    evidence: Path, label: str, report: Report, check_pending: bool = False
) -> None:
    evidence_text = read(evidence)
    for heading in EVIDENCE_HEADINGS:
        if heading not in evidence_text:
            report.error(f"{label}: falta la sección '{heading}'")

    matrix = section(evidence_text, "Matriz de aceptación")
    if not has_markdown_table_rows(matrix):
        report.error(
            f"{label}: 'Matriz de aceptación' sin tabla ni filas verificables"
        )

    if check_pending and (
        "Pendiente antes del cierre" in evidence_text
        or "[comando]" in evidence_text
    ):
        report.error(
            f"{label}: contiene marcadores pendientes en un cambio marcado MERGED"
        )


def check_evidence(change: Path, report: Report) -> None:
    proposal = change / "proposal.md"
    text = read(proposal)
    level_match = LEVEL_ROW.search(text)
    level = int(level_match.group(1)) if level_match else 0
    status_match = STATUS.search(text)
    status = status_match.group(1) if status_match else None

    evidence = change / "evidence.md"
    if not evidence.is_file():
        if level >= 2:
            if status in ("DRAFT", "CLARIFYING"):
                report.warn(
                    f"{change.name}: Nivel {level} en {status} aún sin evidence.md"
                )
            else:
                report.error(f"{change.name}: Nivel {level} sin evidence.md")
        return

    log = change / "log.md"
    is_merged = log.is_file() and "Estado final del cambio: MERGED" in read(log)
    validate_evidence_file(
        evidence, f"{change.name}/evidence.md", report, check_pending=is_merged
    )


def check_changes(spec_dir: Path, report: Report) -> None:
    changes_dir = spec_dir / "changes"
    if not changes_dir.is_dir():
        report.error("No existe spec/changes/")
        return

    for change in sorted(p for p in changes_dir.iterdir() if p.is_dir()):
        if change.name.startswith("_") or change.name.startswith("."):
            continue

        if not (change / "proposal.md").is_file():
            report.warn(f"{change.name}: carpeta sin proposal.md (borrador o plantilla)")
            continue

        check_proposal(change, report)
        if not (change / "log.md").is_file():
            report.error(f"{change.name}: falta log.md")
        check_tasks(change, report)
        check_evidence(change, report)

        log = change / "log.md"
        if log.is_file() and "Estado final del cambio: MERGED" in read(log):
            report.warn(
                f"{change.name}: MERGED en spec/changes/; deberia estar en spec/archive/"
            )


def check_archive(spec_dir: Path, report: Report) -> None:
    archive = spec_dir / "archive"
    if not archive.is_dir():
        report.warn("No existe spec/archive/")
        return

    for change in sorted(p for p in archive.iterdir() if p.is_dir()):
        if change.name.startswith("_") or change.name.startswith("."):
            continue
        if not (change / "log.md").is_file():
            report.warn(f"archive/{change.name}: falta log.md")
        evidence = change / "evidence.md"
        if evidence.is_file():
            validate_evidence_file(
                evidence, f"archive/{change.name}/evidence.md", report
            )


def check_markdown_links(root: Path, report: Report) -> None:
    for md_file in sorted(root.rglob("*.md")):
        if any(part in IGNORED_DIRS for part in md_file.parts):
            continue
        cleaned = FENCED_CODE.sub("", read(md_file))
        cleaned = INLINE_CODE.sub("", cleaned)
        for target in MD_LINK.findall(cleaned):
            if target.startswith(("http://", "https://", "mailto:", "file://", "#")):
                continue
            if any(ch in target for ch in ("<", ">", "[", "]")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            if path_part.startswith("/"):
                resolved = (root / path_part.lstrip("/")).resolve()
            else:
                resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                rel = md_file.relative_to(root)
                report.error(f"Enlace roto en {rel}: '{target}'")


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida una estructura R-SDD.")
    parser.add_argument("--spec-dir", default="spec", help="Directorio /spec a validar")
    parser.add_argument("--root", default=".", help="Raiz del proyecto")
    parser.add_argument(
        "--strict", action="store_true", help="Trata los avisos como errores"
    )
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Comprueba enlaces relativos entre archivos Markdown",
    )
    args = parser.parse_args()

    spec_dir = Path(args.spec_dir).resolve()
    root = Path(args.root).resolve()
    report = Report()

    if not spec_dir.is_dir():
        print(f"ERROR: no existe el directorio {spec_dir}")
        return 1

    check_base(spec_dir, root, report)
    check_living_specs(spec_dir, report)
    check_changes(spec_dir, report)
    check_archive(spec_dir, report)
    if args.check_links:
        check_markdown_links(root, report)

    print(f"R-SDD check: {spec_dir}")
    for message in report.errors:
        print(f"  ERROR  {message}")
    for message in report.warnings:
        print(f"  WARN   {message}")
    print(
        f"Resultado: {len(report.errors)} error(es), {len(report.warnings)} aviso(s)"
    )

    if report.errors:
        return 1
    if args.strict and report.warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
