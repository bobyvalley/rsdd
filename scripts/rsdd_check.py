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
from collections import deque
from pathlib import Path

REQUIRED_BASE = ("CONSTITUTION.md", "PROJECT.md", "STATE.md")
REQ_HEADING = re.compile(r"^###\s+\[([A-Z][A-Z0-9]*)-R(\d+)\]\s+\S", re.MULTILINE)
TASK_LINE = re.compile(r"^\s*-\s*\[[ xX]\]\s+T\d+\b", re.MULTILINE)
TASK_BLOCK = re.compile(
    r"^\s*-\s*\[[ xX]\]\s+(T\d+)\b(.*?)(?=\n\s*-\s*\[[ xX]\]\s+T\d+\b|\n##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
DELTA_REMOVED_ID = re.compile(r"\[([A-Z][A-Z0-9]*-R\d+)\]")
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
        r"^##(?!#)[^\n]*" + re.escape(title) + r"[^\n]*\n(.*?)(?=^##(?!#)|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    return match.group(1) if match else None


def _extract_markdown_table_rows(body: str | None) -> list[list[str]]:
    if not body:
        return []
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    for idx, line in enumerate(lines):
        if TABLE_SEP.match(line) and idx > 0 and lines[idx - 1].startswith("|"):
            rows: list[list[str]] = []
            for row in lines[idx + 1 :]:
                if not row.startswith("|"):
                    break
                if TABLE_SEP.match(row):
                    continue
                cells = [c.strip() for c in row.strip("|").split("|")]
                rows.append(cells)
            return rows
    return []


def has_markdown_table_rows(body: str | None) -> bool:
    return len(_extract_markdown_table_rows(body)) > 0


def _normalize_actor(value: str) -> str:
    cleaned = value.strip().strip("` .")
    return re.sub(r"\s+", " ", cleaned).lower()


def _is_placeholder_value(value: str) -> bool:
    norm = _normalize_actor(value)
    if not norm:
        return True
    if (norm.startswith("[") and norm.endswith("]")) or (norm.startswith("<") and norm.endswith(">")):
        return True
    return norm in {"n/a", "na", "-", "—", "tbd", "todo", "pendiente", "ninguno", "none"}


def _extract_bullet_field(body: str | None, field_name: str) -> str:
    if not body:
        return ""
    m = re.search(rf"^\s*-\s*{re.escape(field_name)}:\s*(.+)$", body, re.MULTILINE)
    return m.group(1).strip() if m else ""


def parse_proposal_parent(text: str) -> str | None:
    """Extrae el identificador opcional Padre/Parent/parent de proposal.md."""
    m = re.search(r"^\s*(?:-\s*)?(?:Padre|Parent|parent)(?:\s*\(opcional\))?:\s*([^\n|]+)", text, re.MULTILINE)
    if not m:
        return None
    raw = m.group(1).strip().strip("` .")
    if not raw or raw.startswith("[") or _is_placeholder_value(raw):
        return None
    return raw


def _epic_exists(spec_dir: Path, parent_id: str) -> bool:
    epics_dir = spec_dir / "product" / "epics"
    if not epics_dir.is_dir():
        return False
    if (epics_dir / parent_id).is_file() or (epics_dir / f"{parent_id}.md").is_file():
        return True
    if any(epics_dir.glob(f"{parent_id}-*.md")):
        return True
    for ep_file in epics_dir.glob("*.md"):
        txt = read(ep_file)
        if f"[{parent_id}:" in txt or f"[{parent_id}]" in txt or f" {parent_id}:" in txt:
            return True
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


def _is_greenfield_with_active_deltas(spec_dir: Path) -> bool:
    archive_dir = spec_dir / "archive"
    if archive_dir.is_dir():
        has_archived = any(
            p.is_dir() and not p.name.startswith(("_", ".")) for p in archive_dir.iterdir()
        )
        if has_archived:
            return False

    changes_dir = spec_dir / "changes"
    if not changes_dir.is_dir():
        return False

    for change in sorted(p for p in changes_dir.iterdir() if p.is_dir()):
        if change.name.startswith(("_", ".")):
            continue
        if not (change / "proposal.md").is_file():
            continue
        deltas_dir = change / "specs"
        if not deltas_dir.is_dir():
            continue
        for delta_file in sorted(deltas_dir.glob("*/spec.md")):
            parsed = parse_delta_ids(read(delta_file))
            if parsed["added"]:
                return True
    return False


def check_living_specs(spec_dir: Path, report: Report) -> None:
    specs_dir = spec_dir / "specs"
    if not specs_dir.is_dir():
        report.error("No existe spec/specs/")
        return

    domain_specs = sorted(
        p for p in specs_dir.glob("*/spec.md") if p.parent.name != "_template"
    )
    if not domain_specs:
        if not _is_greenfield_with_active_deltas(spec_dir):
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


def parse_delta_ids(text: str) -> dict[str, list[str]]:
    """Extrae IDs de requisitos en bloques ADDED, MODIFIED y REMOVED."""
    result: dict[str, list[str]] = {"added": [], "modified": [], "removed": []}
    for key, bucket in (("ADDED", "added"), ("MODIFIED", "modified")):
        sec = section(text, key)
        if sec:
            result[bucket] = [f"{d}-R{n}" for d, n in REQ_HEADING.findall(sec)]
    rem = section(text, "REMOVED")
    if rem:
        seen: list[str] = []
        for req_id in DELTA_REMOVED_ID.findall(rem):
            if req_id not in seen:
                seen.append(req_id)
        result["removed"] = seen
    return result


def check_deltas(spec_dir: Path, change: Path, report: Report) -> list[str]:
    """Valida deltas activos en spec/changes/ contra las specs vivas."""
    deltas_dir = change / "specs"
    if not deltas_dir.is_dir():
        return []

    touched_ids: list[str] = []
    for delta_file in sorted(deltas_dir.glob("*/spec.md")):
        dom = delta_file.parent.name
        parsed = parse_delta_ids(read(delta_file))
        if not (parsed["added"] or parsed["modified"] or parsed["removed"]):
            report.warn(
                f"{change.name}/specs/{dom}/spec.md: no se detectan bloques ADDED/MODIFIED/REMOVED con IDs"
            )
            continue

        touched_ids.extend(parsed["added"])
        touched_ids.extend(parsed["modified"])

        living = spec_dir / "specs" / dom / "spec.md"
        if not living.is_file():
            continue
        living_ids = {f"{d}-R{n}" for d, n in REQ_HEADING.findall(read(living))}

        for req_id in parsed["added"]:
            if req_id in living_ids:
                report.error(
                    f"{change.name}: delta ADDED '{req_id}' ya existe en spec viva '{dom}'"
                )
        for req_id in parsed["modified"]:
            if req_id not in living_ids:
                report.error(
                    f"{change.name}: delta MODIFIED '{req_id}' no existe en spec viva '{dom}'"
                )
        for req_id in parsed["removed"]:
            if req_id not in living_ids:
                report.error(
                    f"{change.name}: delta REMOVED '{req_id}' no existe en spec viva '{dom}'"
                )

    return touched_ids


def check_tasks(
    change: Path, report: Report, delta_ids: list[str] | None = None
) -> None:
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

    # Validar grafo acíclico de dependencias
    deps_map: dict[str, list[str]] = {}
    for match in TASK_BLOCK.finditer(text):
        tid = match.group(1)
        body = match.group(2)
        dep_match = re.search(r"Dependencias:\s*(.+)", body)
        deps = re.findall(r"\bT\d+\b", dep_match.group(1)) if dep_match else []
        deps_map[tid] = deps

    if deps_map:
        indegree = {tid: 0 for tid in deps_map}
        dependents: dict[str, list[str]] = {tid: [] for tid in deps_map}
        has_missing = False
        for tid, deps in deps_map.items():
            for dep in deps:
                if dep == tid:
                    report.error(f"{change.name}/tasks.md: {tid} depende de sí misma")
                    has_missing = True
                elif dep not in deps_map:
                    report.error(
                        f"{change.name}/tasks.md: {tid} depende de tarea inexistente '{dep}'"
                    )
                    has_missing = True
                else:
                    indegree[tid] += 1
                    dependents[dep].append(tid)

        if not has_missing:
            queue = deque(tid for tid, deg in indegree.items() if deg == 0)
            visited = 0
            while queue:
                curr = queue.popleft()
                visited += 1
                for nxt in dependents[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            if visited != len(deps_map):
                report.error(
                    f"{change.name}/tasks.md: ciclo detectado en Dependencias"
                )

    if delta_ids:
        for req_id in delta_ids:
            if req_id not in text:
                report.warn(
                    f"{change.name}/tasks.md: requisito delta '{req_id}' sin tarea asociada en Cubre:"
                )


def validate_evidence_file(
    evidence: Path, label: str, report: Report, check_pending: bool = False
) -> None:
    evidence_text = read(evidence)
    for heading in EVIDENCE_HEADINGS:
        if heading not in evidence_text:
            report.error(f"{label}: falta la sección '{heading}'")

    gates_sec = section(evidence_text, "Puertas deterministas")
    if not has_markdown_table_rows(gates_sec):
        report.error(
            f"{label}: 'Puertas deterministas' sin tabla ni filas verificables"
        )
    elif check_pending:
        for cells in _extract_markdown_table_rows(gates_sec):
            if len(cells) < 3:
                report.error(f"{label}: fila incompleta en 'Puertas deterministas'")
                continue
            gate_name, cmd_raw, res_raw = cells[0], cells[1], cells[2]
            cmd_clean = cmd_raw.strip().strip("`").strip()
            if (
                _is_placeholder_value(cmd_clean)
                or "[comando]" in cmd_clean.lower()
                or "pendiente" in cmd_clean.lower()
            ):
                report.error(
                    f"{label}: compuerta '{gate_name}' declarada sin comando ejecutable verificable"
                )
            res_clean = res_raw.strip().strip("`").strip()
            if _is_placeholder_value(res_clean) or "pendiente" in res_clean.lower():
                report.error(
                    f"{label}: compuerta '{gate_name}' sin resultado de ejecución verificable"
                )
            elif re.search(r"\bexit\s*=\s*([1-9]\d*)\b", res_clean, re.IGNORECASE) or re.match(
                r"^(fail|fallo|error)\b", res_clean, re.IGNORECASE
            ):
                report.error(
                    f"{label}: compuerta '{gate_name}' fallida ({res_clean}); no puede cerrarse como MERGED"
                )

    matrix = section(evidence_text, "Matriz de aceptación")
    if not has_markdown_table_rows(matrix):
        report.error(
            f"{label}: 'Matriz de aceptación' sin tabla ni filas verificables"
        )

    owner = _extract_bullet_field(section(evidence_text, "Identidad del cambio"), "Responsable")
    reviewer = _extract_bullet_field(section(evidence_text, "Revisión independiente"), "Revisor")
    if check_pending and (
        not reviewer or _is_placeholder_value(reviewer) or "[persona o agente" in reviewer.lower()
    ):
        report.error(f"{label}: 'Revisor' sin especificar en 'Revisión independiente'")
    if (
        owner
        and reviewer
        and not _is_placeholder_value(owner)
        and not _is_placeholder_value(reviewer)
        and _normalize_actor(owner) == _normalize_actor(reviewer)
        and _normalize_actor(owner)
    ):
        report.error(
            f"{label}: autorrevisión detectada (INV-05): Responsable y Revisor son idénticos ('{reviewer}')"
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

    active_added: dict[tuple[str, str], list[str]] = {}
    active_touched: dict[tuple[str, str], list[str]] = {}
    parent_map: dict[str, str] = {}

    for change in sorted(p for p in changes_dir.iterdir() if p.is_dir()):
        if change.name.startswith("_") or change.name.startswith("."):
            continue

        if not (change / "proposal.md").is_file():
            report.warn(f"{change.name}: carpeta sin proposal.md (borrador o plantilla)")
            continue

        check_proposal(change, report)
        parent_id = parse_proposal_parent(read(change / "proposal.md"))
        if parent_id:
            if parent_id == change.name:
                report.error(
                    f"{change.name}/proposal.md: parent '{parent_id}' no puede referenciarse a sí mismo"
                )
            elif (spec_dir / "archive" / parent_id).is_dir():
                report.error(
                    f"{change.name}/proposal.md: parent '{parent_id}' ya está archivado en spec/archive/"
                )
            elif (changes_dir / parent_id).is_dir() and (changes_dir / parent_id / "proposal.md").is_file():
                parent_map[change.name] = parent_id
            elif not _epic_exists(spec_dir, parent_id):
                report.error(
                    f"{change.name}/proposal.md: parent '{parent_id}' no existe en spec/changes/ ni en spec/product/epics/"
                )
        if not (change / "log.md").is_file():
            report.error(f"{change.name}: falta log.md")
        delta_ids = check_deltas(spec_dir, change, report)
        check_tasks(change, report, delta_ids=delta_ids)
        check_evidence(change, report)

        deltas_dir = change / "specs"
        if deltas_dir.is_dir():
            for delta_file in sorted(deltas_dir.glob("*/spec.md")):
                dom = delta_file.parent.name
                parsed = parse_delta_ids(read(delta_file))
                for req_id in parsed["added"]:
                    active_added.setdefault((dom, req_id), []).append(change.name)
                for req_id in [*parsed["modified"], *parsed["removed"]]:
                    active_touched.setdefault((dom, req_id), []).append(change.name)

        log = change / "log.md"
        if log.is_file():
            log_text = read(log)
            if "Estado final del cambio: MERGED" in log_text:
                report.warn(
                    f"{change.name}: MERGED en spec/changes/; deberia estar en spec/archive/"
                )
                if any(ph in log_text for ph in ("[Tarea TXX]", "[Fecha]", "[Enlace a")):
                    report.warn(
                        f"{change.name}/log.md: contiene placeholders de plantilla sin completar"
                    )

    for (dom, req_id), changes_list in sorted(active_added.items()):
        if len(changes_list) > 1:
            report.error(
                f"Colisión concurrente ADDED en dominio '{dom}' para '{req_id}': cambios {', '.join(changes_list)}"
            )
    for (dom, req_id), changes_list in sorted(active_touched.items()):
        if len(changes_list) > 1:
            report.warn(
                f"Solapamiento concurrente en dominio '{dom}' para '{req_id}': cambios {', '.join(changes_list)} (coordinar orden de fusión)"
            )

    reported_cycles: set[tuple[str, ...]] = set()
    for start in sorted(parent_map):
        chain: list[str] = [start]
        seen: set[str] = {start}
        curr: str | None = parent_map[start]
        while curr:
            if curr in seen:
                idx = chain.index(curr)
                cycle = chain[idx:]
                key = tuple(sorted(cycle))
                if key not in reported_cycles:
                    reported_cycles.add(key)
                    report.error(
                        f"{start}/proposal.md: ciclo detectado en jerarquía parent ({' -> '.join([*cycle, curr])})"
                    )
                break
            chain.append(curr)
            seen.add(curr)
            curr = parent_map.get(curr)


def check_archive(spec_dir: Path, report: Report) -> None:
    archive = spec_dir / "archive"
    if not archive.is_dir():
        report.warn("No existe spec/archive/")
        return

    for change in sorted(p for p in archive.iterdir() if p.is_dir()):
        if change.name.startswith("_") or change.name.startswith("."):
            continue
        log_file = change / "log.md"
        if not log_file.is_file():
            report.warn(f"archive/{change.name}: falta log.md")
        else:
            log_text = read(log_file)
            if "Estado final del cambio: MERGED" in log_text and any(
                ph in log_text for ph in ("[Tarea TXX]", "[Fecha]", "[Enlace a")
            ):
                report.warn(
                    f"archive/{change.name}/log.md: contiene placeholders de plantilla sin completar"
                )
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
