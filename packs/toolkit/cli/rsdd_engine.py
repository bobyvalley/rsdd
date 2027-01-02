#!/usr/bin/env python3
"""Motor determinista de R-SDD Toolkit (solo biblioteca estándar Python 3).

Implementa:
    - export_change_manifest: compila /spec + cambio a JSON (change-manifest.v1)
    - archive_change: fusiona deltas ADDED/MODIFIED/REMOVED y ejecuta Paso 9
    - build_evidence: genera evidence.md desde resultados reales + reescalado
    - check_runtime_conformance: verifica conformidad Runtime-Compliant
"""

from __future__ import annotations

import ast
import fnmatch
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from collections import Counter, deque
from datetime import date
from pathlib import Path

CLI_DIR = Path(__file__).resolve().parent


def _load_sibling_rsdd():
    sibling = (CLI_DIR / "rsdd.py").resolve()
    for mod_name in ("rsdd", "packs.toolkit.cli.rsdd", "__main__"):
        cached = sys.modules.get(mod_name)
        cached_file = getattr(cached, "__file__", None)
        if cached is not None and cached_file and Path(cached_file).resolve() == sibling and hasattr(cached, "_resolve_repo_root"):
            return cached
    if sibling.is_file():
        spec = importlib.util.spec_from_file_location("rsdd", sibling)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            sys.modules["rsdd"] = mod
            spec.loader.exec_module(mod)
            return mod
    try:
        from packs.toolkit.cli import rsdd as pkg_rsdd  # type: ignore[import-not-found]

        return pkg_rsdd
    except ImportError:
        if str(CLI_DIR) not in sys.path:
            sys.path.insert(0, str(CLI_DIR))
        import rsdd as fallback_rsdd  # noqa: E402

        return fallback_rsdd


rsdd = _load_sibling_rsdd()

REPO_ROOT = rsdd._resolve_repo_root()
SCRIPTS_DIR = REPO_ROOT / "scripts"
TEMPLATES_DIR = REPO_ROOT / "templates"

rsdd_check = rsdd._import_rsdd_check()

TASK_BLOCK_RE = re.compile(
    r"^\s*-\s*\[([ xX])\]\s+(T\d+)\s+(.+?)(?=\n\s*-\s*\[[ xX]\]\s+T\d+\b|\n##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
REQ_BLOCK_RE = re.compile(
    r"(^###\s+\[([A-Z][A-Z0-9]*-R\d+)\]\s+([^\n]+)\n.*?)(?=^###\s+\[[A-Z][A-Z0-9]*-R\d+\]|^##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
REMOVED_LINE_RE = re.compile(r"^\s*-\s*`?\[([A-Z][A-Z0-9]*-R\d+)\]`?\s*([^\n]*)", re.MULTILINE)
AXIS_ROW_RE = re.compile(r"^\|\s*([A-E])\.\s*[^|]+\|\s*([0-2])\s*\|", re.MULTILINE)
BACKTICK_CMD_RE = re.compile(r"`([^`\n]+)`")
VALID_MODEL_TIERS = ("architect", "executor")


def _parse_task_model_tier(body: str, tid: str) -> str | None:
    m = re.search(
        r"^\s*(?:Perfil(?:\s+de)?\s+modelo|Model\s+tier)(?:\s*\(opcional\))?:\s*(.+)$",
        body,
        re.IGNORECASE | re.MULTILINE,
    )
    if not m:
        return None
    raw = m.group(1).strip()
    if (raw.startswith("[") and raw.endswith("]")) or "|" in raw:
        return None
    cleaned = raw.strip("` .").lower()
    if not cleaned or cleaned in ("ninguno", "ninguna", "none", "n/a", "na", "-", "—"):
        return None
    if cleaned not in VALID_MODEL_TIERS:
        raise ValueError(
            f"Perfil modelo inválido para {tid}: '{raw}' (usa: {', '.join(VALID_MODEL_TIERS)})"
        )
    return cleaned


def _parse_tasks_ordered(tasks_text: str) -> list[dict[str, object]]:
    """Extrae tareas de tasks.md y las ordena topológicamente por Dependencias."""
    parsed: list[dict[str, object]] = []
    by_id: dict[str, dict[str, object]] = {}

    for match in TASK_BLOCK_RE.finditer(tasks_text):
        done_flag = match.group(1).lower() == "x"
        tid = match.group(2)
        body = match.group(3).strip()
        first_line = body.splitlines()[0].strip()

        def _field(label: str) -> str:
            m = re.search(rf"^\s*{re.escape(label)}:\s*(.+)$", body, re.MULTILINE)
            return m.group(1).strip() if m else ""

        covers = re.findall(r"[A-Z][A-Z0-9]*-(?:R|NF)\d+", _field("Cubre"))
        deps_raw = _field("Dependencias")
        deps = [d for d in re.findall(r"\bT\d+\b", deps_raw) if d != tid]
        task_obj: dict[str, object] = {
            "id": tid,
            "done": done_flag,
            "description": first_line,
            "covers": covers,
            "verification": _field("Verificación").strip("[]"),
            "dependencies": deps,
            "assignee": _field("Asignable a").strip("[]"),
            "model_tier": _parse_task_model_tier(body, tid),
            "status": _field("Estado") or ("DONE" if done_flag else "PENDING"),
        }
        parsed.append(task_obj)
        by_id[tid] = task_obj

    if not parsed:
        return []

    indegree: dict[str, int] = {t["id"]: 0 for t in parsed}  # type: ignore[index]
    dependents: dict[str, list[str]] = {t["id"]: [] for t in parsed}  # type: ignore[index]
    for t in parsed:
        tid = str(t["id"])
        for dep in t["dependencies"]:  # type: ignore[attr-defined]
            if dep not in by_id:
                raise ValueError(f"La tarea {tid} depende de una tarea inexistente '{dep}'")
            indegree[tid] += 1
            dependents[dep].append(tid)

    queue: deque[str] = deque(str(t["id"]) for t in parsed if indegree[str(t["id"])] == 0)
    ordered: list[dict[str, object]] = []
    while queue:
        curr = queue.popleft()
        ordered.append(by_id[curr])
        for nxt in dependents[curr]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    if len(ordered) != len(parsed):
        raise ValueError("Ciclo detectado en Dependencias de tasks.md")
    return ordered


def _parse_scenarios(block_text: str) -> list[dict[str, object]]:
    scenarios: list[dict[str, object]] = []
    parts = re.split(r"^\s*-\s*Escenario:\s*", block_text, flags=re.MULTILINE)
    for part in parts[1:]:
        lines = part.splitlines()
        name = lines[0].strip()
        given = when = then = ""
        ands: list[str] = []
        for raw in lines[1:]:
            s = raw.strip()
            if s.startswith("- Given "):
                given = s[len("- Given ") :].strip()
            elif s.startswith("- When "):
                when = s[len("- When ") :].strip()
            elif s.startswith("- Then "):
                then = s[len("- Then ") :].strip()
            elif s.startswith("- And "):
                ands.append(s[len("- And ") :].strip())
        scenarios.append(
            {"name": name, "given": given, "when": when, "then": then, "and": ands}
        )
    return scenarios


def _parse_delta_blocks(delta_text: str) -> dict[str, object]:
    added: list[dict[str, object]] = []
    modified: list[dict[str, object]] = []
    removed: list[dict[str, str]] = []

    for key, target in (("ADDED", added), ("MODIFIED", modified)):
        sec = rsdd_check.section(delta_text, key)
        if not sec:
            continue
        for match in REQ_BLOCK_RE.finditer(sec):
            full_block = match.group(1).strip()
            req_id = match.group(2)
            title = match.group(3).strip()
            desc_m = re.search(r"^Descripción:\s*(.+)$", full_block, re.MULTILINE)
            target.append(
                {
                    "id": req_id,
                    "title": title,
                    "description": desc_m.group(1).strip() if desc_m else "",
                    "scenarios": _parse_scenarios(full_block),
                    "raw": full_block,
                }
            )

    rem_sec = rsdd_check.section(delta_text, "REMOVED")
    if rem_sec:
        for match in REMOVED_LINE_RE.finditer(rem_sec):
            removed.append({"id": match.group(1), "reason": match.group(2).lstrip(": ").strip()})
        for match in REQ_BLOCK_RE.finditer(rem_sec):
            if not any(r["id"] == match.group(2) for r in removed):
                removed.append({"id": match.group(2), "reason": match.group(3).strip()})

    return {"added": added, "modified": modified, "removed": removed}


def _parse_axes(proposal_text: str) -> dict[str, int]:
    axes = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for letter, val in AXIS_ROW_RE.findall(proposal_text):
        axes[letter.lower()] = int(val)
    return axes


def _extract_constitution_gates(spec_dir: Path) -> list[str]:
    const = spec_dir / "CONSTITUTION.md"
    if not const.is_file():
        return []
    text = rsdd_check.read(const)
    sec = rsdd_check.section(text, "Calidad") or rsdd_check.section(text, "Puertas") or ""
    cmds: list[str] = []
    for cmd in BACKTICK_CMD_RE.findall(sec):
        if any(ch in cmd for ch in ("[", "]", "<", ">")):
            continue
        if " " in cmd or cmd.endswith(".py"):
            if cmd not in cmds:
                cmds.append(cmd)
    return cmds


def _extract_path_list(text: str, label_prefix: str) -> list[str]:
    m = re.search(
        rf"^(?P<indent>[ \t]*)-\s*{re.escape(label_prefix)}[^:]*:(?P<rest>.*)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    if not m:
        return []

    def _parse_tokens(raw: str) -> list[str]:
        s = raw.strip()
        if not s or _is_unrestricted(s):
            return []
        backticked = [item.strip() for item in BACKTICK_CMD_RE.findall(s) if item.strip()]
        items = backticked if backticked else [p.strip(" []().;") for p in s.split(",")]
        out: list[str] = []
        for item in items:
            norm = item.strip()
            if not norm or norm.lower() in ("ninguno", "ninguna", "n/a") or "|" in norm:
                continue
            out.append(norm)
        return out

    raw_rest = m.group("rest")
    unrestricted = _is_unrestricted(raw_rest)
    cleaned: list[str] = _parse_tokens(raw_rest)
    base_indent = _indent_width(m.group("indent"))
    continuation_indent = base_indent
    continuation_allowed = True
    after_lines = text[m.end() :].splitlines()
    if after_lines and after_lines[0] == "":
        after_lines = after_lines[1:]

    for line in after_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            break
        sub_m = re.match(r"^(?P<subindent>[ \t]*)-\s+(?P<val>.+)$", line)
        if sub_m:
            sub_indent = _indent_width(sub_m.group("subindent"))
            if sub_indent <= base_indent:
                break
            continuation_indent = sub_indent
            continuation_allowed = True
            cleaned.extend(_parse_tokens(sub_m.group("val")))
            continue
        leading_ws = line[: len(line) - len(line.lstrip(" \t"))]
        indent = _indent_width(leading_ws)
        if indent <= base_indent:
            break
        if (
            continuation_allowed
            and not unrestricted
            and _is_continuation_path_line(stripped)
            and indent > continuation_indent
        ):
            cleaned.extend(_parse_tokens(stripped))
            continue
        continuation_allowed = False

    deduped: list[str] = []
    for item in cleaned:
        if item not in deduped:
            deduped.append(item)
    return deduped


def _indent_width(prefix: str) -> int:
    return len(prefix.expandtabs(4))


def _is_unrestricted(raw: str) -> bool:
    lowered = raw.strip().lower()
    return any(
        tok in lowered
        for tok in ("ninguna restricción", "lista de rutas", "sin restricción", "lista de comandos")
    ) or lowered in ("ninguno", "ninguna", "ninguno.", "ninguna.", "n/a", "-")


def _is_continuation_path_line(line: str) -> bool:
    if not line or line[0] in "-*+":
        return False
    if not BACKTICK_CMD_RE.search(line):
        return False
    remainder = BACKTICK_CMD_RE.sub("", line)
    remainder = re.sub(r"\b(?:y|and)\b", "", remainder, flags=re.IGNORECASE)
    remainder = remainder.replace(",", " ").replace(".", " ").strip()
    return not remainder


VALID_NETWORK_POLICIES = ("none", "local", "restricted")


def _extract_network_policy(text: str) -> str | None:
    m = re.search(
        r"^[ \t]*-\s*(?:Red|Network)[^:]*:(?P<rest>.*)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    if not m:
        return None
    raw = m.group("rest").strip().strip("` .").strip()
    if not raw:
        return None
    low = raw.lower()
    if (
        low in ("ninguno", "ninguna", "sin restricción", "sin restriccion", "n/a", "-", "—")
        or (raw.startswith("[") and raw.endswith("]"))
        or "|" in raw
    ):
        return None
    if low not in VALID_NETWORK_POLICIES:
        raise ValueError(
            f"Política de red inválida en proposal.md: '{raw}' (usa: {', '.join(VALID_NETWORK_POLICIES)})"
        )
    return low


def _extract_bullet_items(section_text: str) -> list[str]:
    if not section_text:
        return []
    items: list[str] = []
    current: list[str] | None = None
    for line in section_text.splitlines():
        top_m = re.match(r"^-\s+(.+)$", line)
        if top_m:
            if current:
                items.append("\n".join(current).strip())
            current = [top_m.group(1).strip()]
            continue
        sub_m = re.match(r"^[ \t]+-\s+(.+)$", line)
        if sub_m and current is not None:
            current.append("- " + sub_m.group(1).strip())
            continue
        cont_m = re.match(r"^[ \t]+(\S.*)$", line)
        if cont_m and current:
            current[-1] = current[-1] + " " + cont_m.group(1).strip()
            continue
    if current:
        items.append("\n".join(current).strip())

    filtered: list[str] = []
    for item in items:
        low = item.lower().strip(".")
        if (
            not item
            or low in ("ninguno", "ninguna", "n/a")
            or item.startswith("[Qué queda")
            or item.startswith("RNF del cambio: [")
        ):
            continue
        filtered.append(item)
    return filtered


def export_change_manifest(spec_dir: Path, change_id: str) -> dict[str, object]:
    """Compila /spec + cambio en un diccionario conforme a change-manifest.v1."""
    change_dir = spec_dir / "changes" / change_id
    if not change_dir.is_dir():
        change_dir = spec_dir / "archive" / change_id
    if not change_dir.is_dir():
        raise FileNotFoundError(f"No existe el cambio '{change_id}' en changes/ ni archive/")

    prop_file = change_dir / "proposal.md"
    if not prop_file.is_file():
        raise FileNotFoundError(f"Falta proposal.md en {change_dir}")
    prop_text = rsdd_check.read(prop_file)

    status_m = rsdd_check.STATUS.search(prop_text)
    status = status_m.group(1) if status_m else "DRAFT"
    axes = _parse_axes(prop_text)
    risk = rsdd.classify_risk(axes["a"], axes["b"], axes["c"], axes["d"], axes["e"])
    level_m = rsdd_check.LEVEL_ROW.search(prop_text)
    declared_level = int(level_m.group(1)) if level_m else 0
    effective_level = max(int(risk["level"]), declared_level)

    q_sec = rsdd_check.section(prop_text, "Preguntas abiertas") or ""
    open_questions = [
        line.strip()
        for line in q_sec.splitlines()
        if re.match(r"^\s*-\s*\[\s\]", line)
    ]

    domains: dict[str, object] = {}
    specs_dir = change_dir / "specs"
    if specs_dir.is_dir():
        for delta_file in sorted(specs_dir.glob("*/spec.md")):
            dom = delta_file.parent.name
            parsed_delta = _parse_delta_blocks(rsdd_check.read(delta_file))
            domains[dom] = {
                "added": [{k: v for k, v in item.items() if k != "raw"} for item in parsed_delta["added"]],  # type: ignore[index]
                "modified": [{k: v for k, v in item.items() if k != "raw"} for item in parsed_delta["modified"]],  # type: ignore[index]
                "removed": parsed_delta["removed"],
            }

    tasks_file = change_dir / "tasks.md"
    tasks = _parse_tasks_ordered(rsdd_check.read(tasks_file)) if tasks_file.is_file() else []
    objective = (rsdd_check.section(prop_text, "Por qué") or "").strip()
    scope = {
        "allowed_paths": _extract_path_list(prop_text, "Rutas permitidas"),
        "read_only_contracts": _extract_path_list(prop_text, "Contratos de solo lectura"),
    }
    acceptance_criteria = _extract_bullet_items(
        rsdd_check.section(prop_text, "Criterios de aceptación") or ""
    )
    out_of_scope = _extract_bullet_items(
        rsdd_check.section(prop_text, "Fuera de alcance") or ""
    )

    return {
        "schema_version": "1.2",
        "change_id": change_id,
        "parent": rsdd_check.parse_proposal_parent(prop_text),
        "status": status,
        "level": effective_level,
        "override": risk["override"],
        "objective": objective,
        "scope": scope,
        "permissions": {
            "network": _extract_network_policy(prop_text),
            "allowed_commands": _extract_path_list(prop_text, "Comandos permitidos"),
        },
        "acceptance_criteria": acceptance_criteria,
        "out_of_scope": out_of_scope,
        "axes": axes,
        "open_questions": open_questions,
        "constitution_gates": _extract_constitution_gates(spec_dir),
        "domains": domains,
        "tasks": tasks,
        "git_base": rsdd._git_short_head(spec_dir.parent),
    }


def _clean_modified_block(raw_block: str) -> str:
    lines: list[str] = []
    skipping_motivo = False
    for line in raw_block.splitlines():
        stripped = line.strip()
        if stripped.startswith("Motivo del cambio:"):
            skipping_motivo = True
            continue
        if skipping_motivo:
            if not stripped or stripped.startswith(("Descripción:", "#", "- ")):
                skipping_motivo = False
            else:
                continue
        lines.append(line)
    return "\n".join(lines).strip()


def _apply_delta_to_living_spec(
    living_text: str,
    delta_text: str,
    change_id: str,
    today: str,
) -> tuple[str, dict[str, list[str]]]:
    parsed = _parse_delta_blocks(delta_text)
    summary: dict[str, list[str]] = {"added": [], "modified": [], "removed": []}
    updated = living_text

    # 1. REMOVED
    for item in parsed["removed"]:  # type: ignore[index]
        req_id = item["id"]
        pattern = re.compile(
            rf"^###\s+\[{re.escape(req_id)}\]\s+[^\n]+\n.*?(?=^###\s+\[[A-Z][A-Z0-9]*-R\d+\]|^##\s|\Z)",
            re.MULTILINE | re.DOTALL,
        )
        updated, count = pattern.subn("", updated, count=1)
        if count:
            summary["removed"].append(req_id)

    # 2. MODIFIED
    for item in parsed["modified"]:  # type: ignore[index]
        req_id = str(item["id"])
        clean_block = _clean_modified_block(str(item["raw"]))
        pattern = re.compile(
            rf"^###\s+\[{re.escape(req_id)}\]\s+[^\n]+\n.*?(?=^###\s+\[[A-Z][A-Z0-9]*-R\d+\]|^##\s|\Z)",
            re.MULTILINE | re.DOTALL,
        )
        updated, count = pattern.subn(clean_block + "\n\n", updated, count=1)
        if count:
            summary["modified"].append(req_id)

    # 3. ADDED
    for item in parsed["added"]:  # type: ignore[index]
        req_id = str(item["id"])
        if re.search(rf"^###\s+\[{re.escape(req_id)}\]", updated, re.MULTILINE):
            continue
        clean_block = str(item["raw"]).strip()
        anchor = re.search(r"^##\s+3\.", updated, re.MULTILINE)
        if anchor:
            idx = anchor.start()
            updated = updated[:idx].rstrip() + "\n\n" + clean_block + "\n\n" + updated[idx:]
        else:
            updated = updated.rstrip() + "\n\n" + clean_block + "\n"
        summary["added"].append(req_id)

    # 4. Sincronización e historial
    if rsdd_check.SYNC_DATE.search(updated):
        updated = re.sub(
            r"Última sincronización:[^\n]*",
            f"Última sincronización: {today} (cambio {change_id})",
            updated,
            count=1,
        )
    if "## 6. Historial de cambios" in updated:
        updated = updated.rstrip() + f"\n| {change_id} | {today} | Fusión automática de deltas |\n"

    updated = re.sub(r"\n{3,}", "\n\n", updated).rstrip() + "\n"
    return updated, summary


def _remove_active_change_from_state(state_text: str, change_id: str) -> str:
    sec_m = re.search(
        r"(^##\s+1\.\s+Cambios activos[^\n]*\n)(.*?)(?=^##\s|\Z)",
        state_text,
        re.MULTILINE | re.DOTALL,
    )
    if not sec_m:
        return state_text

    body = sec_m.group(2)
    lines = body.splitlines(keepends=True)
    out_lines: list[str] = []
    in_table = False
    sep_idx: int | None = None
    num_cols = 6
    data_rows_kept = 0
    removed = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("|"):
            if not in_table:
                in_table = True
                out_lines.append(line)
                continue
            if sep_idx is None and re.match(r"^\|\s*[-: ]+\|", stripped):
                sep_idx = len(out_lines)
                num_cols = max(1, stripped.strip("|").count("|") + 1)
                out_lines.append(line)
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            first_cell = cells[0].strip("`[] ") if cells else ""
            if first_cell == change_id:
                removed = True
                continue
            if first_cell and first_cell != "—":
                data_rows_kept += 1
            out_lines.append(line)
        else:
            if in_table and removed and data_rows_kept == 0 and sep_idx is not None:
                empty_cells = ["—"] * max(1, num_cols - 1) + ["Ninguno"]
                empty_row = "| " + " | ".join(empty_cells) + " |\n"
                out_lines.insert(sep_idx + 1, empty_row)
                removed = False
            in_table = False
            out_lines.append(line)

    if in_table and removed and data_rows_kept == 0 and sep_idx is not None:
        empty_cells = ["—"] * max(1, num_cols - 1) + ["Ninguno"]
        empty_row = "| " + " | ".join(empty_cells) + " |\n"
        out_lines.insert(sep_idx + 1, empty_row)

    new_body = "".join(out_lines)
    return state_text[: sec_m.start(2)] + new_body + state_text[sec_m.end(2) :]


def _append_archive_event_to_state(state_text: str, change_id: str, today: str) -> str:
    sec_m = re.search(
        r"(^##\s+2\.\s+Última acción relevante[^\n]*\n)(.*?)(?=^##\s|\Z)",
        state_text,
        re.MULTILINE | re.DOTALL,
    )
    if not sec_m:
        return state_text
    body = sec_m.group(2)
    if change_id in body:
        return state_text
    event_line = f"- {today}: archivado cambio `{change_id}` vía `rsdd change archive`.\n"
    stripped = body.strip()
    if stripped.startswith("- [Fecha/hora]:"):
        new_body = "\n" + event_line + "\n"
    else:
        new_body = "\n" + event_line + body.lstrip("\n")
        if not new_body.endswith("\n\n") and sec_m.end(2) < len(state_text):
            new_body = new_body.rstrip("\n") + "\n\n"
    return state_text[: sec_m.start(2)] + new_body + state_text[sec_m.end(2) :]


def _collect_active_change_row(change_dir: Path) -> str:
    prop_file = change_dir / "proposal.md"
    prop_text = rsdd_check.read(prop_file) if prop_file.is_file() else ""
    parent_id = rsdd_check.parse_proposal_parent(prop_text)
    level_m = rsdd_check.LEVEL_ROW.search(prop_text)
    nivel = f"N{level_m.group(1)}" if level_m else "N?"
    status_m = rsdd_check.STATUS.search(prop_text)
    estado = status_m.group(1) if status_m else "DRAFT"
    autor_m = re.search(r"^Autor:\s*([^|\n]+)", prop_text, re.MULTILINE)
    autor = autor_m.group(1).strip() if autor_m else "—"

    specs_dir = change_dir / "specs"
    doms = sorted(p.parent.name for p in specs_dir.glob("*/spec.md")) if specs_dir.is_dir() else []
    dominios = ", ".join(doms) or "—"

    tasks_file = change_dir / "tasks.md"
    proxima = "Planificar"
    if tasks_file.is_file():
        t_text = rsdd_check.read(tasks_file)
        m_pend = re.search(r"^\s*-\s*\[\s\]\s+(T\d+)\b", t_text, re.MULTILINE)
        if m_pend:
            proxima = f"Completar {m_pend.group(1)}"
        elif re.search(r"^\s*-\s*\[[xX]\]\s+T\d+\b", t_text, re.MULTILINE):
            proxima = "Cerrar y archivar"

    id_label = f"↳ {change_dir.name} (padre: {parent_id})" if parent_id else change_dir.name
    return f"| {id_label} | {nivel} | {dominios} | {autor} | {estado} | {proxima} |"


def sync_state(spec_dir: Path, *, check_only: bool = False) -> dict[str, object]:
    """Reconstruye determinísticamente '## 1. Cambios activos' en STATE.md preservando ## 2..## 6."""
    state_file = spec_dir / "STATE.md"
    if not state_file.is_file():
        raise FileNotFoundError(f"No existe {state_file}")

    original_text = rsdd_check.read(state_file)
    today = date.today().isoformat()

    changes_dir = spec_dir / "changes"
    active_dirs = (
        sorted(
            p
            for p in changes_dir.iterdir()
            if p.is_dir() and not p.name.startswith((".", "_")) and (p / "proposal.md").is_file()
        )
        if changes_dir.is_dir()
        else []
    )
    archive_dir = spec_dir / "archive"
    archived_dirs = (
        sorted(p for p in archive_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
        if archive_dir.is_dir()
        else []
    )

    parents_map: dict[str, str] = {}
    for d in active_dirs:
        p_id = rsdd_check.parse_proposal_parent(rsdd_check.read(d / "proposal.md"))
        if p_id:
            parents_map[d.name] = p_id

    ordered_active = sorted(
        active_dirs,
        key=lambda d: (parents_map.get(d.name, d.name), 1 if d.name in parents_map else 0, d.name),
    )

    table_lines = [
        "| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |",
        "|---|---|---|---|---|---|",
    ]
    if ordered_active:
        table_lines.extend(_collect_active_change_row(d) for d in ordered_active)
    else:
        table_lines.append("| — | — | — | — | — | Ninguno |")

    archived_names = [d.name for d in archived_dirs]
    if archived_names:
        archived_str = ", ".join(f"`{name}`" for name in archived_names)
        summary_line = (
            f"Cambios archivados: {archived_str}."
            if active_dirs
            else f"No hay cambios activos. Los cambios {archived_str} están archivados."
        )
    else:
        summary_line = "" if active_dirs else "No hay cambios activos ni archivados."

    new_sec1_body = "\n" + "\n".join(table_lines) + "\n"
    if summary_line:
        new_sec1_body += "\n" + summary_line + "\n"

    updated_text = original_text
    sec_m = re.search(
        r"(^##\s+1\.\s+Cambios activos[^\n]*\n)(.*?)(?=^##\s|\Z)",
        updated_text,
        re.MULTILINE | re.DOTALL,
    )
    if sec_m:
        trailing_nl = "\n" if sec_m.end(2) < len(updated_text) else ""
        updated_text = updated_text[: sec_m.start(2)] + new_sec1_body + trailing_nl + updated_text[sec_m.end(2) :]

    if archived_names:
        latest_arch = archived_names[-1]
        sync_m = re.search(r"Última sincronización de specs:[^\n]*", updated_text)
        if sync_m and latest_arch not in sync_m.group(0):
            updated_text = re.sub(
                r"Última sincronización de specs:[^\n]*",
                f"Última sincronización de specs: {today} ({latest_arch})",
                updated_text,
                count=1,
            )

    changed = updated_text.replace("\r\n", "\n").strip() != original_text.replace("\r\n", "\n").strip()
    if not check_only and changed:
        updated_text = re.sub(
            r"Última actualización:[^\n]*",
            f"Última actualización: {today} por rsdd state sync",
            updated_text,
            count=1,
        )
        state_file.write_text(updated_text, encoding="utf-8")

    return {
        "in_sync": (not changed) if check_only else True,
        "changed": changed,
        "active_changes": [d.name for d in ordered_active],
        "archived_changes": archived_names,
        "parents": parents_map,
    }


def _scaffold_new_living_spec(dom: str, today: str, change_id: str) -> str:
    """Crea el esqueleto limpio de una spec viva nueva sin bloques placeholder ni fila [NNN-slug]."""
    tpl = rsdd_check.read(TEMPLATES_DIR / "spec-viva.md")
    # 1. Eliminar la fila placeholder | [NNN-slug] | ... | en ## 6 antes de sustituir [NNN-slug] en cabecera
    text = re.sub(
        r"^\|[^\n]*\[NNN-slug\][^\n]*\|\s*\n?",
        "",
        tpl,
        flags=re.MULTILINE,
    )
    text = (
        text.replace("[Nombre del Dominio]", dom)
        .replace("[Persona o equipo]", "Equipo del repositorio")
        .replace("[YYYY-MM-DD]", today)
        .replace("[NNN-slug]", change_id)
    )
    # 2. Eliminar bloques placeholder [DOM-R01]/[DOM-R02] en ## 2
    text = re.sub(
        r"(^##\s+2\.\s+Requisitos funcionales y escenarios[^\n]*\n).*?(?=^##\s+3\.)",
        r"\1\n",
        text,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    # 3. Sustituir placeholders de ejemplo en ## 1, ## 3, ## 4 y ## 5 por texto neutro del dominio
    text = re.sub(
        r"(^##\s+1\.\s+Propósito y fronteras[^\n]*\n).*?(?=^##\s+2\.)",
        rf"\1\n- Qué resuelve este dominio: responsabilidades normativas del dominio `{dom}`.\n"
        rf"- Qué NO pertenece a este dominio: responsabilidades externas a `{dom}`.\n\n",
        text,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    text = re.sub(
        r"(^##\s+3\.\s+Reglas de negocio e invariantes[^\n]*\n).*?(?=^##\s+4\.)",
        rf"\1\n- [INV-01] Todo requisito de `{dom}` mantiene coherencia con sus escenarios verificables.\n\n",
        text,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    text = re.sub(
        r"(^##\s+4\.\s+Requisitos no funcionales[^\n]*\n).*?(?=^##\s+5\.)",
        rf"\1\n- Verificabilidad: los escenarios de `{dom}` se validan de forma determinista.\n\n",
        text,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    text = re.sub(
        r"(^##\s+5\.\s+Dependencias y contratos[^\n]*\n).*?(?=^##\s+6\.)",
        rf"\1\n- Contratos y dependencias de `{dom}` documentados conforme evolucionan sus deltas.\n\n",
        text,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    return text


def archive_change(
    spec_dir: Path,
    change_id: str,
    *,
    dry_run: bool = False,
    skip_close_check: bool = False,
) -> dict[str, object]:
    """Fusiona deltas en specs vivas, archiva el cambio y actualiza STATE.md."""
    change_dir = spec_dir / "changes" / change_id
    if not change_dir.is_dir():
        raise FileNotFoundError(f"No existe el cambio activo {change_dir}")

    if not skip_close_check and not dry_run:
        report = rsdd.close_check(spec_dir, change_id)
        if report.errors:
            raise ValueError("El cambio no supera close-check:\n- " + "\n- ".join(report.errors))

    today = date.today().isoformat()
    domain_summaries: dict[str, dict[str, list[str]]] = {}
    new_living_contents: dict[Path, str] = {}

    specs_dir = change_dir / "specs"
    if specs_dir.is_dir():
        for delta_file in sorted(specs_dir.glob("*/spec.md")):
            dom = delta_file.parent.name
            living_path = spec_dir / "specs" / dom / "spec.md"
            if living_path.is_file():
                living_text = rsdd_check.read(living_path)
            else:
                living_text = _scaffold_new_living_spec(dom, today, change_id)
            merged_text, summary = _apply_delta_to_living_spec(
                living_text, rsdd_check.read(delta_file), change_id, today
            )
            new_living_contents[living_path] = merged_text
            domain_summaries[dom] = summary

    if dry_run:
        return {"dry_run": True, "change_id": change_id, "domains": domain_summaries}

    for living_path, content in new_living_contents.items():
        living_path.parent.mkdir(parents=True, exist_ok=True)
        living_path.write_text(content, encoding="utf-8")

    log_file = change_dir / "log.md"
    if log_file.is_file():
        log_text = rsdd_check.read(log_file)
        final_state_re = re.compile(r"(?:\*\*)?Estado final del cambio(?:\*\*)?:(?:\*\*)?[^\n]*")
        if final_state_re.search(log_text):
            log_text = final_state_re.sub("Estado final del cambio: MERGED", log_text)
        else:
            log_text = log_text.rstrip() + "\n\nEstado final del cambio: MERGED\n"
        ev_sec_m = re.search(
            r"(^##\s+Evidencia de cierre[^\n]*\n)(.*?)(?=^##\s|\Z)",
            log_text,
            re.MULTILINE | re.DOTALL,
        )
        if ev_sec_m and any(tok in ev_sec_m.group(2) for tok in ("[Enlace a", "[Resumen", "Pendiente")):
            closure_body = (
                "\n- Expediente: [`evidence.md`](evidence.md).\n"
                f"- Fusión y archivo: completado el {today} vía `rsdd change archive` en `spec/archive/{change_id}/`.\n"
            )
            log_text = log_text[: ev_sec_m.start(2)] + closure_body + log_text[ev_sec_m.end(2) :]
        log_file.write_text(log_text, encoding="utf-8")

    ev_file = change_dir / "evidence.md"
    if ev_file.is_file():
        ev_text = rsdd_check.read(ev_file)
        unif_m = re.search(
            r"(^##\s+8\.\s+Unificación[^\n]*\n)(.*?)(?=^##\s|\Z)",
            ev_text,
            re.MULTILINE | re.DOTALL,
        )
        if unif_m and any(
            tok in unif_m.group(2)
            for tok in ("se sella al ejecutar", "activo en", "Pendiente", "[spec/specs/")
        ):
            unif_domains = (
                ", ".join(f"`spec/specs/{d}/spec.md`" for d in sorted(domain_summaries)) or "N/A"
            )
            unif_body = (
                f"\n- Deltas fusionados en: {unif_domains}.\n"
                f"- `STATE.md` actualizado: {today} ({change_id}).\n"
                f"- Cambio archivado en: `spec/archive/{change_id}/`.\n"
                "- Versión / changelog: según corresponda.\n"
            )
            ev_text = ev_text[: unif_m.start(2)] + unif_body + ev_text[unif_m.end(2) :]
            ev_file.write_text(ev_text, encoding="utf-8")

    tasks_file = change_dir / "tasks.md"
    if tasks_file.is_file():
        tasks_text = rsdd_check.read(tasks_file)
        if not re.search(r"^\s*-\s*\[\s\]\s+T\d+\b", tasks_text, re.MULTILINE):
            chk_m = re.search(
                r"(^##\s+Checklist de cierre[^\n]*\n)(.*?)(?=^##\s|\Z)",
                tasks_text,
                re.MULTILINE | re.DOTALL,
            )
            if chk_m:
                sealed_chk = re.sub(
                    r"^(\s*-\s*)\[\s\]", r"\1[x]", chk_m.group(2), flags=re.MULTILINE
                )
                tasks_text = tasks_text[: chk_m.start(2)] + sealed_chk + tasks_text[chk_m.end(2) :]
                tasks_file.write_text(tasks_text, encoding="utf-8")

    archive_dest = spec_dir / "archive" / change_id
    archive_dest.parent.mkdir(parents=True, exist_ok=True)
    if archive_dest.exists():
        raise FileExistsError(f"Ya existe {archive_dest} en archive/")
    shutil.move(str(change_dir), str(archive_dest))

    state_file = spec_dir / "STATE.md"
    if state_file.is_file():
        state_text = rsdd_check.read(state_file)
        state_text = _remove_active_change_from_state(state_text, change_id)
        state_text = _append_archive_event_to_state(state_text, change_id, today)
        state_text = re.sub(
            r"Última sincronización de specs:[^\n]*",
            f"Última sincronización de specs: {today} ({change_id})",
            state_text,
        )
        state_text = re.sub(
            r"Última actualización:[^\n]*",
            f"Última actualización: {today} por rsdd change archive",
            state_text,
        )
        state_file.write_text(state_text, encoding="utf-8")
        sync_state(spec_dir, check_only=False)

    return {
        "dry_run": False,
        "change_id": change_id,
        "archived_to": str(archive_dest),
        "domains": domain_summaries,
    }


VALID_TASK_STATUSES = {
    "PENDING",
    "IN_PROGRESS",
    "DONE",
    "DONE_WITH_CONCERNS",
    "NEEDS_CONTEXT",
    "BLOCKED",
}


def _apply_task_statuses(tasks_file: Path, task_updates: list[dict[str, object]]) -> list[str]:
    if not tasks_file.is_file() or not task_updates:
        return []
    text = rsdd_check.read(tasks_file)
    updated_ids: list[str] = []
    for item in task_updates:
        if not isinstance(item, dict):
            continue
        tid = str(item.get("id", "")).strip()
        if not tid:
            continue
        status = str(item.get("status", "DONE")).strip().upper()
        if status not in VALID_TASK_STATUSES:
            raise ValueError(f"Estado de tarea inválido para {tid}: '{status}'")
        mark = "x" if status in ("DONE", "DONE_WITH_CONCERNS") else " "
        pattern = re.compile(
            rf"^(\s*-\s*\[)[ xX](\]\s+{re.escape(tid)}\b.+?)(?=\n\s*-\s*\[[ xX]\]\s+T\d+\b|\n##\s|\Z)",
            re.MULTILINE | re.DOTALL,
        )

        def _repl(match: re.Match[str]) -> str:
            body = re.sub(
                r"^(\s*Estado:\s*)[^\n]*$",
                rf"\g<1>{status}",
                match.group(2),
                count=1,
                flags=re.MULTILINE,
            )
            return f"{match.group(1)}{mark}{body}"

        new_text, count = pattern.subn(_repl, text, count=1)
        if count:
            text = new_text
            updated_ids.append(tid)
    if updated_ids:
        tasks_file.write_text(text, encoding="utf-8")
    return updated_ids


def _compute_diff_hash(repo_root: Path, base: str, head: str) -> str:
    fallback = f"`git diff {base}..{head}`"
    if not base or not head or base == head:
        return fallback
    try:
        res = subprocess.run(
            ["git", "-C", str(repo_root), "diff", f"{base}..{head}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
        if res.returncode == 0:
            digest = hashlib.sha256(res.stdout.encode("utf-8")).hexdigest()
            return f"sha256:{digest} (`git diff {base}..{head}`)"
    except (OSError, subprocess.SubprocessError):
        pass
    return fallback


def _compute_working_tree_hash(
    repo_root: Path,
    base_ref: str,
    files: list[str] | None = None,
) -> str:
    hasher = hashlib.sha256()
    has_changes = False
    norm_files: list[str] | None = (
        [f.replace("\\", "/").strip() for f in files if f.strip()] if files is not None else None
    )
    if norm_files is not None and len(norm_files) == 0:
        digest = hasher.hexdigest()
        return f"sha256:{digest} (clean working-tree at {base_ref})"

    try:
        diff_cmd = ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "diff", "HEAD"]
        if norm_files is not None:
            diff_cmd.extend(["--", *norm_files])
        res = subprocess.run(
            diff_cmd,
            capture_output=True,
            timeout=5,
            check=False,
        )
        if res.returncode != 0:
            fallback_cmd = ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "diff"]
            if norm_files is not None:
                fallback_cmd.extend(["--", *norm_files])
            res = subprocess.run(
                fallback_cmd,
                capture_output=True,
                timeout=5,
                check=False,
            )
        if res.returncode == 0 and res.stdout:
            hasher.update(res.stdout)
            has_changes = True

        untracked_res = subprocess.run(
            ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "ls-files", "-z", "--others", "--exclude-standard"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
        if untracked_res.returncode == 0:
            untracked = sorted(
                p.replace("\\", "/") for p in untracked_res.stdout.split("\0") if p
            )
            if norm_files is not None:
                allowed_set = set(norm_files)
                untracked = [u for u in untracked if u in allowed_set]
            for rel in untracked:
                fpath = repo_root / rel
                if fpath.is_file():
                    hasher.update(f"\n--- UNTRACKED {rel} ---\n".encode("utf-8"))
                    with fpath.open("rb") as fh:
                        while chunk := fh.read(65536):
                            hasher.update(chunk)
                    has_changes = True
    except (OSError, subprocess.SubprocessError):
        return f"`git diff {base_ref}..HEAD`"

    digest = hasher.hexdigest()
    if not has_changes:
        return f"sha256:{digest} (clean working-tree at {base_ref})"
    return f"sha256:{digest} (working-tree over {base_ref})"


def validate_evidence_input(results: object) -> str:
    """Valida el contrato versionado evidence-input.v1 (Esquema B) antes de construir evidencia."""
    if not isinstance(results, dict):
        raise ValueError("La entrada de evidencia debe ser un objeto JSON")

    raw_ver = results.get("schema_version")
    sv = "1.0" if raw_ver is None else str(raw_ver)
    if sv not in ("1.0", "evidence-input.v1"):
        raise ValueError(
            f"Versión de contrato evidence-input no soportada: '{raw_ver}' (soportada: '1.0')"
        )

    for list_field in ("gates", "matrix", "decisions", "tasks"):
        val = results.get(list_field)
        if val is not None:
            if not isinstance(val, list) or not all(isinstance(item, dict) for item in val):
                raise ValueError(f"'{list_field}' debe ser una lista de objetos")
            if list_field == "tasks":
                for item in val:
                    if not item.get("id") or not item.get("status"):
                        raise ValueError("Cada elemento de 'tasks' debe incluir 'id' y 'status'")

    for dict_field in ("review", "observed_risk"):
        val = results.get(dict_field)
        if val is not None and not isinstance(val, dict):
            raise ValueError(f"'{dict_field}' debe ser un objeto")

    review_val = results.get("review")
    if isinstance(review_val, dict) and review_val.get("findings") is not None:
        findings_val = review_val["findings"]
        if not isinstance(findings_val, list) or not all(isinstance(item, dict) for item in findings_val):
            raise ValueError("'review.findings' debe ser una lista de objetos")

    trace_val = results.get("execution_trace")
    if trace_val is not None:
        if not isinstance(trace_val, list) or not all(isinstance(item, dict) for item in trace_val):
            raise ValueError("'execution_trace' debe ser una lista de objetos")
        for item in trace_val:
            task_id = item.get("task_id")
            cmd = item.get("command")
            exit_code = item.get("exit_code")
            if not isinstance(task_id, str) or not task_id.strip():
                raise ValueError("Cada elemento de 'execution_trace' debe incluir 'task_id' no vacío")
            if not isinstance(cmd, str) or not cmd.strip():
                raise ValueError("Cada elemento de 'execution_trace' debe incluir 'command' no vacío")
            if isinstance(exit_code, bool) or not isinstance(exit_code, int):
                raise ValueError("Cada elemento de 'execution_trace' debe incluir 'exit_code' entero")
            if item.get("summary") is not None and not isinstance(item.get("summary"), str):
                raise ValueError("'execution_trace[].summary' debe ser texto")

    return sv


def build_evidence_with_summary(
    spec_dir: Path,
    change_id: str,
    results: dict[str, object],
    *,
    json_out: Path | None = None,
) -> tuple[Path, bool, dict[str, object]]:
    """Genera evidence.md + resumen estructurado (Esquema C) y actualiza tasks.md si aplica."""
    validate_evidence_input(results)
    change_dir = spec_dir / "changes" / change_id
    if not change_dir.is_dir():
        raise FileNotFoundError(f"No existe el cambio {change_dir}")

    prop_text = rsdd_check.read(change_dir / "proposal.md")
    declared_axes = _parse_axes(prop_text)
    declared_risk = rsdd.classify_risk(
        declared_axes["a"], declared_axes["b"], declared_axes["c"], declared_axes["d"], declared_axes["e"]
    )
    declared_level = int(declared_risk["level"])

    obs = results.get("observed_risk") or {}
    if not isinstance(obs, dict):
        raise ValueError("'observed_risk' debe ser un objeto")
    oa = int(obs.get("a", declared_axes["a"]))
    ob = int(obs.get("b", declared_axes["b"]))
    oc = int(obs.get("c", declared_axes["c"]))
    od = int(obs.get("d", declared_axes["d"]))
    oe = int(obs.get("e", declared_axes["e"]))
    obs_risk = rsdd.classify_risk(oa, ob, oc, od, oe)
    observed_level = int(obs_risk["level"])

    rescaled = observed_level > declared_level
    final_level = max(declared_level, observed_level)

    today = date.today().isoformat()
    base = str(results.get("base") or rsdd._git_short_head(spec_dir.parent) or "HEAD~1")
    head = str(results.get("head") or rsdd._git_short_head(spec_dir.parent) or "HEAD")
    diff_hash_line = _compute_diff_hash(spec_dir.parent, base, head)

    gates = results.get("gates") or []
    gate_rows: list[str] = []
    for g in gates:
        if not isinstance(g, dict):
            continue
        g_name = g.get("name", "Puerta")
        g_cmd = str(g.get("command", "")).strip()
        if not g_cmd or g_cmd.lower() in ("n/a", "na", "none", "-", "—", "[comando]"):
            raise ValueError(f"Compuerta '{g_name}' sin comando ejecutable verificable")
        g_res = str(g.get("result", "")).strip()
        g_exit = g.get("exit_code")
        if g_exit is not None:
            exit_int = int(g_exit)
            if not g_res:
                g_res = f"OK (exit={exit_int})" if exit_int == 0 else f"FAIL (exit={exit_int})"
            elif "exit" not in g_res.lower():
                g_res = f"{g_res} (exit={exit_int})"
        if not g_res:
            g_res = "OK"
        gate_rows.append(f"| {g_name} | `{g_cmd}` | {g_res} |")
    if not gate_rows:
        gate_rows = ["| Validación | `python scripts/rsdd_check.py --spec-dir spec --strict` | OK |"]

    matrix = results.get("matrix") or []
    matrix_rows = [
        f"| {m.get('criterion', 'DOM-R01')} | {m.get('verification', 'test')} | {m.get('evidence', 'OK')} |"
        for m in matrix if isinstance(m, dict)
    ] or ["| DOM-R01 | Ejecución automatizada | OK |"]

    implementer = str(results.get("implementer") or results.get("owner") or "runtime / agente ejecutor").strip()
    review = results.get("review") or {}
    reviewer = str(review.get("reviewer", "revisor-independiente") if isinstance(review, dict) else "revisor-independiente").strip()
    norm_impl = re.sub(r"\s+", " ", implementer.strip().strip("` .").lower())
    norm_rev = re.sub(r"\s+", " ", reviewer.strip().strip("` .").lower())
    if norm_impl and norm_rev and norm_impl == norm_rev:
        raise ValueError(
            f"Autorrevisión prohibida (INV-05): 'implementer' y 'review.reviewer' no pueden ser idénticos ('{reviewer}')"
        )
    scope = review.get("scope", "spec, deltas, constitución, criterios y riesgos") if isinstance(review, dict) else "spec, deltas"
    res_txt = review.get("result", "aprobado") if isinstance(review, dict) else "aprobado"
    findings = review.get("findings", []) if isinstance(review, dict) else []
    finding_lines = [
        f"  - [{f.get('id', 'H01')}] {f.get('severity', 'LOW')} ({f.get('criterion', 'N/A')}): {f.get('detail', '')} -> {f.get('disposition', 'fixed')}"
        for f in findings if isinstance(f, dict)
    ] or ["  - Ningún hallazgo bloqueante."]

    decisions = results.get("decisions") or []
    dec_rows = [
        f"| {d.get('id', 'D01')} | {d.get('detail', '')} | {d.get('risk', 'bajo')} | {d.get('evidence', 'N/A')} | {d.get('disposition', 'aceptada')} |"
        for d in decisions if isinstance(d, dict)
    ] or ["| D01 | Sin supuestos materiales adicionales | bajo | N/A | aceptada |"]

    just = obs.get("justifications", {}) if isinstance(obs.get("justifications"), dict) else {}
    rescaled_msg = (
        f"Sí: nivel subió de {declared_level} a {final_level}; requiere aprobación humana."
        if rescaled
        else "No."
    )
    domains = sorted(p.parent.name for p in (change_dir / "specs").glob("*/spec.md")) if (change_dir / "specs").is_dir() else []

    execution_trace = results.get("execution_trace") or []
    trace_section: list[str] = []
    if execution_trace:
        trace_rows = [
            f"| {str(step['task_id']).strip()} | `{str(step['command']).strip()}` | {int(step['exit_code'])} | {str(step.get('summary', '')).strip() or '—'} |"
            for step in execution_trace
            if isinstance(step, dict)
        ]
        if trace_rows:
            trace_section = [
                "## 9. Traza de ejecución",
                "",
                "| Tarea | Comando | Exit | Resumen |",
                "|---|---|---:|---|",
                *trace_rows,
                "",
            ]

    content = "\n".join(
        [
            f"# EVIDENCE — [{change_id}]",
            "",
            "## 1. Identidad del cambio",
            "",
            f"- Cambio: `{change_id}`.",
            f"- Nivel declarado: {declared_level}.",
            f"- Specs afectadas: {', '.join(domains) or 'ninguna'}.",
            f"- Referencia de spec: deltas en `spec/changes/{change_id}/specs/`.",
            f"- Responsable: {implementer}.",
            f"- Fecha de cierre: {today}.",
            "",
            "## 2. Candidato congelado",
            "",
            f"- Base: `{base}`.",
            f"- Cabeza revisada: `{head}`.",
            f"- Hash del diff: {diff_hash_line}.",
            f"- Referencia de spec: `spec/specs/` sincronizada con `{change_id}`.",
            "- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.",
            "",
            "## 3. Puertas deterministas",
            "",
            "| Puerta | Comando | Resultado |",
            "|---|---|---|",
            *gate_rows,
            "",
            "## 4. Matriz de aceptación",
            "",
            "| Criterio | Verificación | Evidencia |",
            "|---|---|---|",
            *matrix_rows,
            "",
            "## 5. Revisión independiente",
            "",
            f"- Revisor: {reviewer}.",
            f"- Alcance: {scope}.",
            "- Hallazgos:",
            *finding_lines,
            f"- Resultado: {res_txt}.",
            "",
            "## 6. Decisiones y supuestos",
            "",
            "| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |",
            "|---|---|---|---|---|",
            *dec_rows,
            "",
            "## 7. Riesgo observado",
            "",
            "| Eje | Declarado | Observado | Justificación |",
            "|---|---|---:|---|",
            f"| A. Alcance | {declared_axes['a']} | {oa} | {just.get('a', 'Observado en diff')} |",
            f"| B. Reversibilidad | {declared_axes['b']} | {ob} | {just.get('b', 'Observado en diff')} |",
            f"| C. Incertidumbre | {declared_axes['c']} | {oc} | {just.get('c', 'Observado en diff')} |",
            f"| D. Personas | {declared_axes['d']} | {od} | {just.get('d', 'Observado en diff')} |",
            f"| E. Exposición | {declared_axes['e']} | {oe} | {just.get('e', 'Observado en diff')} |",
            "",
            f"- Nivel observado: {observed_level}. Nivel final: {final_level}.",
            f"- Override aplicado: {'Sí' if obs_risk['override'] else 'No'}.",
            f"- Reescalado: {rescaled_msg}",
            "",
            "## 8. Unificación",
            "",
            f"- Deltas a fusionar en: {', '.join(f'spec/specs/{d}/spec.md' for d in domains) or 'N/A'} (se sella al ejecutar `change archive`).",
            "- `STATE.md`: se actualiza al ejecutar `change archive`.",
            f"- Cambio archivado en: activo en `spec/changes/{change_id}/` (destino `spec/archive/{change_id}/`).",
            "- Versión / changelog: según corresponda.",
            "",
            *trace_section,
        ]
    )

    ev_path = change_dir / "evidence.md"
    ev_path.write_text(content, encoding="utf-8")

    task_updates = results.get("tasks") or []
    tasks_updated = (
        _apply_task_statuses(change_dir / "tasks.md", task_updates)
        if isinstance(task_updates, list)
        else []
    )

    try:
        rel_ev = ev_path.relative_to(spec_dir.parent).as_posix()
    except ValueError:
        rel_ev = str(ev_path)

    summary: dict[str, object] = {
        "schema_version": "1.3",
        "change_id": change_id,
        "implementer": implementer,
        "evidence_path": rel_ev,
        "date": today,
        "base": base,
        "head": head,
        "diff_hash": diff_hash_line,
        "declared_level": declared_level,
        "observed_level": observed_level,
        "final_level": final_level,
        "override": bool(obs_risk["override"]),
        "rescaled": rescaled,
        "gates": gates if isinstance(gates, list) else [],
        "matrix": matrix if isinstance(matrix, list) else [],
        "review": review if isinstance(review, dict) else {},
        "tasks_updated": tasks_updated,
        "execution_trace": execution_trace if isinstance(execution_trace, list) else [],
    }
    if json_out is not None:
        json_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return ev_path, rescaled, summary


def build_evidence(
    spec_dir: Path,
    change_id: str,
    results: dict[str, object],
    *,
    json_out: Path | None = None,
) -> tuple[Path, bool]:
    """Genera evidence.md desde resultados reales y detecta reescalado obligatorio."""
    ev_path, rescaled, _ = build_evidence_with_summary(
        spec_dir, change_id, results, json_out=json_out
    )
    return ev_path, rescaled


def check_runtime_conformance(
    spec_dir: Path,
    root: Path,
    change_id: str,
    *,
    verify_diff_hash: bool = False,
) -> rsdd_check.Report:
    """Verifica conformidad Runtime-Compliant para un cambio en changes/ o archive/."""
    report = rsdd_check.Report()
    rsdd_check.check_base(spec_dir, root, report)
    rsdd_check.check_living_specs(spec_dir, report)
    rsdd_check.check_changes(spec_dir, report)
    rsdd_check.check_archive(spec_dir, report)

    in_changes = (spec_dir / "changes" / change_id).is_dir()
    in_archive = (spec_dir / "archive" / change_id).is_dir()
    if not in_changes and not in_archive:
        report.error(f"No existe el cambio '{change_id}' en changes/ ni en archive/")
        return report

    if in_changes:
        cc_report = rsdd.close_check(spec_dir, change_id)
        report.errors.extend(cc_report.errors)
        report.warnings.extend(cc_report.warnings)
        change_dir = spec_dir / "changes" / change_id
    else:
        change_dir = spec_dir / "archive" / change_id
        log_file = change_dir / "log.md"
        if not log_file.is_file() or "Estado final del cambio: MERGED" not in rsdd_check.read(log_file):
            report.error(f"archive/{change_id}/log.md: no declara 'Estado final del cambio: MERGED'")

        prop_text = rsdd_check.read(change_dir / "proposal.md") if (change_dir / "proposal.md").is_file() else ""
        level_m = rsdd_check.LEVEL_ROW.search(prop_text)
        level = int(level_m.group(1)) if level_m else 0
        ev_file = change_dir / "evidence.md"
        if level >= 2:
            if not ev_file.is_file():
                report.error(f"archive/{change_id}: Nivel {level} sin evidence.md")
            else:
                rsdd_check.validate_evidence_file(
                    ev_file, f"archive/{change_id}/evidence.md", report, check_pending=True
                )

        # Comprobar que deltas fueron fusionados en specs vivas
        specs_dir = change_dir / "specs"
        if specs_dir.is_dir():
            for delta_file in sorted(specs_dir.glob("*/spec.md")):
                dom = delta_file.parent.name
                living = spec_dir / "specs" / dom / "spec.md"
                if not living.is_file():
                    report.error(f"archive/{change_id}: falta spec viva fusionada para dominio '{dom}'")
                    continue
                living_text = rsdd_check.read(living)
                parsed = _parse_delta_blocks(rsdd_check.read(delta_file))
                for item in [*parsed["added"], *parsed["modified"]]:  # type: ignore[index]
                    req_id = str(item["id"])
                    if not re.search(rf"^###\s+\[{re.escape(req_id)}\]", living_text, re.MULTILINE):
                        report.error(f"archive/{change_id}: requisito '{req_id}' no fusionado en specs/{dom}/spec.md")
                for item in parsed["removed"]:  # type: ignore[index]
                    req_id = str(item["id"])
                    if re.search(rf"^###\s+\[{re.escape(req_id)}\]", living_text, re.MULTILINE):
                        report.error(f"archive/{change_id}: requisito eliminado '{req_id}' sigue en specs/{dom}/spec.md")

    # Cobertura de requisitos delta en matriz de aceptación
    ev_file = change_dir / "evidence.md"
    specs_dir = change_dir / "specs"
    if ev_file.is_file() and specs_dir.is_dir():
        matrix_sec = rsdd_check.section(rsdd_check.read(ev_file), "Matriz de aceptación") or ""
        for delta_file in sorted(specs_dir.glob("*/spec.md")):
            parsed = _parse_delta_blocks(rsdd_check.read(delta_file))
            for item in [*parsed["added"], *parsed["modified"]]:  # type: ignore[index]
                req_id = str(item["id"])
                if req_id not in matrix_sec:
                    report.error(f"{change_id}/evidence.md: requisito '{req_id}' sin fila en Matriz de aceptación")

    if verify_diff_hash and ev_file.is_file():
        cand_sec = rsdd_check.section(rsdd_check.read(ev_file), "Candidato congelado") or ""
        m_hash = re.search(
            r"sha256:([0-9a-f]{64})\s*\(`git diff ([^\s`]+)\.\.([^\s`]+)`\)",
            cand_sec,
        )
        if not m_hash:
            report.error(
                f"{change_id}/evidence.md: candidato congelado sin sha256 verificable (--verify-diff-hash)"
            )
        else:
            expected_hex, base_ref, head_ref = m_hash.group(1), m_hash.group(2), m_hash.group(3)
            actual_line = _compute_diff_hash(root, base_ref, head_ref)
            m_act = re.search(r"sha256:([0-9a-f]{64})", actual_line)
            if not m_act:
                report.error(
                    f"{change_id}/evidence.md: no se pudo recomputar git diff {base_ref}..{head_ref} en {root}"
                )
            elif m_act.group(1) != expected_hex:
                report.error(
                    f"{change_id}/evidence.md: huella sha256 del candidato congelado no coincide con el árbol Git actual (evidencia obsoleta)"
                )

    return report


def compute_metrics(spec_dir: Path, *, max_active_wip: int = 3) -> dict[str, object]:
    """Calcula métricas de verificación (VER-R07) en modo solo lectura sobre /spec."""
    specs_dir = spec_dir / "specs"
    living_specs = (
        [p for p in sorted(specs_dir.glob("*/spec.md")) if p.parent.name != "_template"]
        if specs_dir.is_dir()
        else []
    )
    requirements_total = sum(
        len(rsdd_check.REQ_HEADING.findall(rsdd_check.read(p))) for p in living_specs
    )

    changes_dir = spec_dir / "changes"
    archive_dir = spec_dir / "archive"
    active_dirs = (
        sorted(p for p in changes_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
        if changes_dir.is_dir()
        else []
    )
    archived_dirs = (
        sorted(p for p in archive_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
        if archive_dir.is_dir()
        else []
    )

    by_level = {"0": 0, "1": 0, "2": 0, "3": 0}
    task_counts: list[int] = []
    oversized_changes: list[str] = []
    tasks_total = 0
    tasks_without_verification = 0
    delta_reqs_total = 0
    delta_reqs_uncovered = 0
    evaluated = 0
    rescaled_count = 0
    findings_disp = {"fixed": 0, "accepted": 0, "rejected": 0}
    findings_sev = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}

    for ch in [*active_dirs, *archived_dirs]:
        prop_file = ch / "proposal.md"
        if prop_file.is_file():
            prop_text = rsdd_check.read(prop_file)
            lvl_m = rsdd_check.LEVEL_ROW.search(prop_text)
            if lvl_m and lvl_m.group(1) in by_level:
                by_level[lvl_m.group(1)] += 1

        tasks_file = ch / "tasks.md"
        if tasks_file.is_file():
            t_text = rsdd_check.read(tasks_file)
            blocks = list(rsdd_check.TASK_BLOCK.finditer(t_text))
            count_t = len(blocks)
            if count_t > 0:
                task_counts.append(count_t)
                tasks_total += count_t
                if count_t > 15:
                    oversized_changes.append(ch.name)
                for bm in blocks:
                    ver_m = re.search(r"^\s*Verificación:\s*(.*)$", bm.group(2), re.MULTILINE)
                    ver_val = ver_m.group(1).strip() if ver_m else ""
                    if not ver_val or ver_val.startswith("["):
                        tasks_without_verification += 1

        ev_file = ch / "evidence.md"
        ev_text = rsdd_check.read(ev_file) if ev_file.is_file() else ""
        if ev_file.is_file():
            evaluated += 1
            decl_m = re.search(r"Nivel declarado:\s*(\d)", ev_text)
            obs_m = re.search(r"Nivel observado:\s*(\d)", ev_text)
            is_rescaled = bool(re.search(r"Reescalado:\s*S[íi]\b", ev_text, re.IGNORECASE))
            if decl_m and obs_m and int(obs_m.group(1)) > int(decl_m.group(1)):
                is_rescaled = True
            if is_rescaled:
                rescaled_count += 1

            rev_sec = rsdd_check.section(ev_text, "Revisión independiente") or ""
            for fm in re.finditer(
                r"^\s*-\s*\[[^\]]+\]\s*(HIGH|MEDIUM|LOW)\b.*?(fixed|accepted|rejected)\b",
                rev_sec,
                re.IGNORECASE | re.MULTILINE,
            ):
                sev = fm.group(1).upper()
                disp = fm.group(2).lower()
                findings_sev[sev] += 1
                findings_disp[disp] += 1

        ch_specs = ch / "specs"
        if ch_specs.is_dir():
            matrix_sec = rsdd_check.section(ev_text, "Matriz de aceptación") or "" if ev_text else ""
            for delta_file in sorted(ch_specs.glob("*/spec.md")):
                parsed = _parse_delta_blocks(rsdd_check.read(delta_file))
                req_ids = [str(item["id"]) for item in [*parsed["added"], *parsed["modified"]]]  # type: ignore[index]
                delta_reqs_total += len(req_ids)
                if ev_text:
                    for req_id in req_ids:
                        if req_id not in matrix_sec:
                            delta_reqs_uncovered += 1

    avg_tasks = round(sum(task_counts) / len(task_counts), 2) if task_counts else 0.0
    max_tasks = max(task_counts) if task_counts else 0
    rate_pct = round((rescaled_count / evaluated) * 100.0, 2) if evaluated else 0.0

    open_debt_items = 0
    state_file = spec_dir / "STATE.md"
    if state_file.is_file():
        debt_sec = rsdd_check.section(rsdd_check.read(state_file), "Deuda o avisos recientes") or ""
        for raw_line in debt_sec.splitlines():
            dm = re.match(r"^\s*-\s+(.+)$", raw_line)
            if dm and not dm.group(1).strip().lower().startswith("ningun"):
                open_debt_items += 1

    alerts: list[str] = []
    if oversized_changes:
        alerts.append(
            f"{len(oversized_changes)} cambio(s) superan 15 tareas (ART-NF03): {', '.join(oversized_changes)}"
        )
    if tasks_without_verification > 0:
        alerts.append(f"{tasks_without_verification} tarea(s) sin Verificación explícita")
    if delta_reqs_uncovered > 0:
        alerts.append(f"{delta_reqs_uncovered} requisito(s) delta sin fila en Matriz de aceptación")
    if rate_pct > 25.0:
        alerts.append(f"Tasa de reescalado elevada ({rate_pct}%)")
    if max_active_wip > 0 and len(active_dirs) > max_active_wip:
        alerts.append(
            f"Demasiados cambios activos simultáneos ({len(active_dirs)} > límite WIP {max_active_wip}): cierra o archiva cambios antes de abrir nuevos"
        )

    return {
        "metrics_version": "1.0",
        "living_specs_count": len(living_specs),
        "requirements_total": requirements_total,
        "changes": {
            "active": len(active_dirs),
            "archived": len(archived_dirs),
            "max_wip": max_active_wip,
            "by_level": by_level,
        },
        "size": {
            "avg_tasks": avg_tasks,
            "max_tasks": max_tasks,
            "oversized_changes": oversized_changes,
        },
        "rescaling": {
            "evaluated": evaluated,
            "rescaled_count": rescaled_count,
            "rate_pct": rate_pct,
        },
        "traceability": {
            "tasks_total": tasks_total,
            "tasks_without_verification": tasks_without_verification,
            "delta_reqs_total": delta_reqs_total,
            "delta_reqs_uncovered_in_matrix": delta_reqs_uncovered,
        },
        "findings": {
            **findings_disp,
            "by_severity": findings_sev,
        },
        "open_debt_items": open_debt_items,
        "alerts": alerts,
    }


def format_metrics_markdown(metrics: dict[str, object]) -> str:
    """Formatea el resumen de métricas (VER-R07) en Markdown legible."""
    ch = metrics["changes"]  # type: ignore[assignment]
    sz = metrics["size"]  # type: ignore[assignment]
    rs = metrics["rescaling"]  # type: ignore[assignment]
    tr = metrics["traceability"]  # type: ignore[assignment]
    fn = metrics["findings"]  # type: ignore[assignment]
    sev = fn["by_severity"]  # type: ignore[index]
    alerts = metrics["alerts"]  # type: ignore[assignment]

    lines = [
        "# Métricas de verificación R-SDD (`VER-R07`)",
        "",
        "| Indicador | Valor |",
        "|---|---:|",
        f"| Specs vivas (dominios) | {metrics['living_specs_count']} |",
        f"| Requisitos en specs vivas | {metrics['requirements_total']} |",
        f"| Cambios activos / archivados | {ch['active']} / {ch['archived']} |",
        f"| Tamaño medio / máx. de `tasks.md` | {sz['avg_tasks']} / {sz['max_tasks']} tareas |",
        f"| Reescalados (`evidence.md`) | {rs['rescaled_count']}/{rs['evaluated']} ({rs['rate_pct']}%) |",
        f"| Tareas totales / sin verificación | {tr['tasks_total']} / {tr['tasks_without_verification']} |",
        f"| Requisitos delta / sin matriz | {tr['delta_reqs_total']} / {tr['delta_reqs_uncovered_in_matrix']} |",
        f"| Hallazgos (`fixed`/`accepted`/`rejected`) | {fn['fixed']} / {fn['accepted']} / {fn['rejected']} (HIGH: {sev['HIGH']}, MEDIUM: {sev['MEDIUM']}, LOW: {sev['LOW']}) |",
        f"| Avisos abiertos en `STATE.md` | {metrics['open_debt_items']} |",
        "",
        "## Alertas accionables",
        "",
    ]
    if alerts:
        lines.extend(f"- {a}" for a in alerts)
    else:
        lines.append("- Ninguna alerta activa.")
    return "\n".join(lines)


AMBIGUOUS_SPEC_RE = re.compile(
    r"\b(r[aá]pido|r[aá]pidamente|eficiente|eficientemente|f[aá]cilmente|adecuadamente|fast|efficiently|easily|appropriate|etc\.?)\b",
    re.IGNORECASE,
)

SECRET_LEAK_RE = re.compile(
    r"(?:\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAKIA[0-9A-Z]{16}\b|-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----)"
)


def _ast_call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


_JAVA_ASSERT_RE = re.compile(
    r"(?:\bassert\w*\s*\(|\bassert\s+|\bverify\w*\s*\(|\bexpect\s*\(|\bfail\s*\(|\bshould\w*|\bcheck\w*\s*\(|\bandExpect\s*\(|\bexpectStatus\s*\(|\bexpectBody\s*\(|\bthen\s*\()",
    re.IGNORECASE,
)
_JAVA_AT_TEST_RE = re.compile(r"(?m)^\s*@Test\b(?:\s*\(([^)]*)\))?")
_JAVA_ANNOTATION_RE = re.compile(r"^\s*@[A-Za-z_][A-Za-z0-9_.]*(?:\s*\([^)]*\))?\s*")
_JAVA_METHOD_NAME_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\([^;{}()]*\)\s*(?:throws\s+[^{]+)?\{")


def _strip_java_comments_and_strings(code: str) -> str:
    out: list[str] = []
    i = 0
    n = len(code)
    while i < n:
        ch = code[i]
        nxt = code[i + 1] if i + 1 < n else ""
        if ch == "/" and nxt == "/":
            i += 2
            while i < n and code[i] != "\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            i += 2
            while i + 1 < n and not (code[i] == "*" and code[i + 1] == "/"):
                if code[i] == "\n":
                    out.append("\n")
                i += 1
            i += 2
            continue
        if code[i : i + 3] == '"""':
            i += 3
            out.append('""')
            while i < n and code[i : i + 3] != '"""':
                if code[i] == "\\" and i + 1 < n:
                    if code[i + 1] == "\n":
                        out.append("\n")
                    i += 2
                    continue
                if code[i] == "\n":
                    out.append("\n")
                i += 1
            i += 3
            continue
        if ch == '"':
            i += 1
            out.append('""')
            while i < n and code[i] != '"':
                if code[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if code[i] == "\n":
                    out.append("\n")
                i += 1
            i += 1
            continue
        if ch == "'":
            i += 1
            out.append("''")
            while i < n and code[i] != "'":
                if code[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if code[i] == "\n":
                    out.append("\n")
                i += 1
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _lint_java_empty_tests(tf_text: str, rel_tf: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    cleaned = _strip_java_comments_and_strings(tf_text)
    for match in _JAVA_AT_TEST_RE.finditer(cleaned):
        ann_args = match.group(1) or ""
        if re.search(r"\bexpected\s*=", ann_args):
            continue
        offset = match.end()
        while True:
            ann_m = _JAVA_ANNOTATION_RE.match(cleaned[offset:])
            if not ann_m:
                break
            offset += ann_m.end()
        tail = cleaned[offset:]
        m_sig = _JAVA_METHOD_NAME_RE.search(tail)
        if not m_sig:
            continue
        method_name = m_sig.group(1)
        brace_start = offset + m_sig.end() - 1
        depth = 0
        brace_end = -1
        for pos in range(brace_start, len(cleaned)):
            c = cleaned[pos]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    brace_end = pos
                    break
        if brace_end == -1:
            continue
        body = cleaned[brace_start + 1 : brace_end]
        if not _JAVA_ASSERT_RE.search(body):
            sig_line = cleaned[: offset + m_sig.start()].count("\n") + 1
            findings.append(
                {
                    "severity": "MEDIUM",
                    "code": "TEST-NO-ASSERTION",
                    "file": rel_tf,
                    "line": sig_line,
                    "detail": f"Test Java '{method_name}' sin aserciones detectables",
                }
            )
    return findings


_COMPOSE_IMAGE_RE = re.compile(r"^\s*image\s*:\s*['\"]?([^'\"\s#]+)['\"]?", re.IGNORECASE)
_DOCKERFILE_FROM_RE = re.compile(
    r"^\s*FROM\s+(?:--platform=\S+\s+)?([^\s#]+)(?:\s+AS\s+([^\s#]+))?",
    re.IGNORECASE,
)
_INTERP_LATEST_RE = re.compile(r"(?::latest$|(?:[:-])latest\})", re.IGNORECASE)


def _is_unpinned_docker_image_ref(img: str) -> bool:
    if "${" in img or img.startswith("$"):
        return bool(_INTERP_LATEST_RE.search(img))
    img_no_digest = img.split("@", 1)[0]
    last_segment = img_no_digest.rsplit("/", 1)[-1]
    return img_no_digest.lower().endswith(":latest") or ("@" not in img and ":" not in last_segment)


def _lint_docker_unpinned_images(root: Path, skip_dirs: set[str]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    if not root.is_dir():
        return findings
    root_resolved = root.resolve()
    for fpath in rsdd_check.iter_project_files(root_resolved, skip_dirs=skip_dirs):
        name_low = fpath.name.lower()
        is_compose = (
            name_low.startswith(("docker-compose", "compose")) and name_low.endswith((".yml", ".yaml"))
        )
        is_dockerfile = (
            name_low == "dockerfile"
            or name_low.startswith("dockerfile.")
            or name_low.endswith(".dockerfile")
        )
        if not (is_compose or is_dockerfile):
            continue
        try:
            rel_f = fpath.relative_to(root_resolved).as_posix()
        except ValueError:
            rel_f = str(fpath)
        try:
            lines = fpath.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        stages: set[str] = set()
        for lineno, line in enumerate(lines, start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if is_compose:
                m = _COMPOSE_IMAGE_RE.match(line)
                if not m:
                    continue
                img = m.group(1).strip()
                if _is_unpinned_docker_image_ref(img):
                    findings.append(
                        {
                            "severity": "MEDIUM",
                            "code": "DOCKER-UNPINNED-IMAGE",
                            "file": rel_f,
                            "line": lineno,
                            "detail": f"Imagen Docker sin versión pineada: '{img}'",
                        }
                    )
            else:
                m = _DOCKERFILE_FROM_RE.match(line)
                if not m:
                    continue
                img = m.group(1).strip()
                alias = m.group(2).strip().lower() if m.group(2) else ""
                if img.lower() != "scratch" and img.lower() not in stages:
                    if _is_unpinned_docker_image_ref(img):
                        findings.append(
                            {
                                "severity": "MEDIUM",
                                "code": "DOCKER-UNPINNED-IMAGE",
                                "file": rel_f,
                                "line": lineno,
                                "detail": f"Imagen base Dockerfile sin versión pineada: '{img}'",
                            }
                        )
                if alias:
                    stages.add(alias)
    return findings


def lint_quality(spec_dir: Path, root: Path, *, check_tests: bool = True) -> dict[str, object]:
    """Auditoría estática determinista de ambigüedad en specs, verde falso en tests y Docker."""
    spec_findings: list[dict[str, object]] = []
    test_findings: list[dict[str, object]] = []
    infra_findings: list[dict[str, object]] = []

    spec_files: list[Path] = []
    specs_dir = spec_dir / "specs"
    if specs_dir.is_dir():
        spec_files.extend(p for p in sorted(specs_dir.glob("*/spec.md")) if p.parent.name != "_template")
    changes_dir = spec_dir / "changes"
    if changes_dir.is_dir():
        for ch in sorted(p for p in changes_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
            if (ch / "specs").is_dir():
                spec_files.extend(sorted((ch / "specs").glob("*/spec.md")))
            if not (ch / "proposal.md").is_file():
                continue
            tasks_file = ch / "tasks.md"
            if tasks_file.is_file():
                t_count = len(rsdd_check.TASK_LINE.findall(rsdd_check.read(tasks_file)))
                if t_count > 15:
                    try:
                        rel_t = tasks_file.relative_to(root).as_posix()
                    except ValueError:
                        rel_t = str(tasks_file)
                    spec_findings.append(
                        {
                            "severity": "MEDIUM",
                            "code": "CHANGE-TOO-MANY-TASKS",
                            "file": rel_t,
                            "line": 1,
                            "detail": f"{ch.name}: {t_count} tareas (>15 según ART-NF03); divide en cambios hijos con 'parent:'",
                        }
                    )
            if (ch / "specs").is_dir():
                delta_files = sorted((ch / "specs").glob("*/spec.md"))
                total_reqs = 0
                for df in delta_files:
                    parsed_d = rsdd_check.parse_delta_ids(rsdd_check.read(df))
                    total_reqs += len(parsed_d["added"]) + len(parsed_d["modified"]) + len(parsed_d["removed"])
                if total_reqs > 8 or len(delta_files) > 3:
                    prop_f = ch / "proposal.md"
                    try:
                        rel_p = prop_f.relative_to(root).as_posix()
                    except ValueError:
                        rel_p = str(prop_f)
                    spec_findings.append(
                        {
                            "severity": "LOW",
                            "code": "CHANGE-OVERSIZED-DELTA",
                            "file": rel_p,
                            "line": 1,
                            "detail": f"{ch.name}: delta desproporcionado ({total_reqs} requisitos en {len(delta_files)} dominio(s)); considera trocear con 'parent:'",
                        }
                    )

    for sf in spec_files:
        try:
            rel_sf = sf.relative_to(root).as_posix()
        except ValueError:
            rel_sf = str(sf)
        in_fence = False
        for lineno, line in enumerate(rsdd_check.read(sf).splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            scen_m = re.match(r"^\s*-\s*(Given|When|Then)\s+(.*)$", line)
            if scen_m:
                val = scen_m.group(2).strip()
                if (
                    len(val) < 6
                    or val.lower() in ("todo", "tbd", "...", "xxx")
                    or (val.startswith("[") and val.endswith("]"))
                ):
                    spec_findings.append(
                        {
                            "severity": "HIGH",
                            "code": "SPEC-TRIVIAL-SCENARIO",
                            "file": rel_sf,
                            "line": lineno,
                            "detail": f"Cláusula '{scen_m.group(1)}' vacía o trivial: '{val}'",
                        }
                    )
            if (stripped.startswith("Descripción:") or (scen_m and scen_m.group(1) == "Then")) and AMBIGUOUS_SPEC_RE.search(line):
                    if not re.search(r"(\d|<|>|%|\bms\b)", line, re.IGNORECASE):
                        spec_findings.append(
                            {
                                "severity": "LOW",
                                "code": "SPEC-AMBIGUOUS-TERM",
                                "file": rel_sf,
                                "line": lineno,
                                "detail": f"Término ambiguo sin umbral numérico en '{stripped[:80]}'",
                            }
                        )

    if spec_dir.is_dir():
        for md_file in sorted(spec_dir.rglob("*.md")):
            try:
                rel_spec = md_file.relative_to(spec_dir).as_posix()
            except ValueError:
                rel_spec = md_file.name
            if rel_spec.startswith("archive/") or "/archive/" in rel_spec:
                continue
            try:
                rel_md = md_file.relative_to(root).as_posix()
            except ValueError:
                rel_md = str(md_file)
            for lineno, line in enumerate(rsdd_check.read(md_file).splitlines(), start=1):
                if SECRET_LEAK_RE.search(line):
                    spec_findings.append(
                        {
                            "severity": "HIGH",
                            "code": "SPEC-SECRET-LEAK",
                            "file": rel_md,
                            "line": lineno,
                            "detail": "Posible secreto o credencial detectado (prohibido por INV-04)",
                        }
                    )

    skip_dirs = {".git", "node_modules", "target", "build", "dist", ".venv", "venv", "__pycache__", "archive"}
    root_resolved = root.resolve()
    if check_tests and root_resolved.is_dir():
        for tf in rsdd_check.iter_project_files(root_resolved, skip_dirs=skip_dirs):
            name = tf.name
            is_py_test = name.endswith(".py") and (name.startswith("test_") or name.endswith("_test.py"))
            is_java_test = name.endswith(("Test.java", "Tests.java", "IT.java"))
            is_js_ts_test = name.endswith((".test.ts", ".test.js", ".spec.ts", ".spec.js"))
            if not (is_py_test or is_java_test or is_js_ts_test):
                continue
            try:
                rel_tf = tf.relative_to(root_resolved).as_posix()
            except ValueError:
                rel_tf = str(tf)

            try:
                tf_text = tf.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for lineno, line in enumerate(tf_text.splitlines(), start=1):
                if SECRET_LEAK_RE.search(line):
                    test_findings.append(
                        {
                            "severity": "HIGH",
                            "code": "TEST-SECRET-LEAK",
                            "file": rel_tf,
                            "line": lineno,
                            "detail": "Posible secreto o credencial detectado en test (prohibido por INV-04)",
                        }
                    )

            if is_py_test:
                try:
                    tree = ast.parse(tf_text, filename=str(tf))
                except SyntaxError:
                    continue
                for node in ast.walk(tree):
                    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        continue
                    if not node.name.startswith("test_"):
                        continue
                    has_assert = False
                    for sub in ast.walk(node):
                        if isinstance(sub, ast.Assert):
                            has_assert = True
                            if isinstance(sub.test, ast.Constant) and sub.test.value is True:
                                test_findings.append(
                                    {
                                        "severity": "HIGH",
                                        "code": "TEST-TAUTOLOGY",
                                        "file": rel_tf,
                                        "line": sub.lineno,
                                        "detail": f"{node.name}: aserción tautológica 'assert True'",
                                    }
                                )
                        elif isinstance(sub, ast.Call):
                            cname = _ast_call_name(sub.func)
                            if cname.startswith("assert") or cname in ("fail", "raises"):
                                has_assert = True
                            if cname == "assertTrue" and len(sub.args) == 1 and isinstance(sub.args[0], ast.Constant) and sub.args[0].value is True:
                                test_findings.append(
                                    {
                                        "severity": "HIGH",
                                        "code": "TEST-TAUTOLOGY",
                                        "file": rel_tf,
                                        "line": sub.lineno,
                                        "detail": f"{node.name}: aserción tautológica 'assertTrue(True)'",
                                    }
                                )
                            elif cname == "assertFalse" and len(sub.args) == 1 and isinstance(sub.args[0], ast.Constant) and sub.args[0].value is False:
                                test_findings.append(
                                    {
                                        "severity": "HIGH",
                                        "code": "TEST-TAUTOLOGY",
                                        "file": rel_tf,
                                        "line": sub.lineno,
                                        "detail": f"{node.name}: aserción tautológica 'assertFalse(False)'",
                                    }
                                )
                            elif (
                                cname == "assertEqual"
                                and len(sub.args) == 2
                                and isinstance(sub.args[0], ast.Constant)
                                and isinstance(sub.args[1], ast.Constant)
                                and sub.args[0].value == sub.args[1].value
                            ):
                                test_findings.append(
                                    {
                                        "severity": "HIGH",
                                        "code": "TEST-TAUTOLOGY",
                                        "file": rel_tf,
                                        "line": sub.lineno,
                                        "detail": f"{node.name}: aserción tautológica 'assertEqual' sobre constantes idénticas",
                                    }
                                )
                    if not has_assert:
                        test_findings.append(
                            {
                                "severity": "MEDIUM",
                                "code": "TEST-NO-ASSERTION",
                                "file": rel_tf,
                                "line": node.lineno,
                                "detail": f"Test '{node.name}' sin aserciones detectables",
                            }
                        )
                    for dec in node.decorator_list:
                        if isinstance(dec, ast.Call) and _ast_call_name(dec.func) == "skip":
                            if not dec.args or (isinstance(dec.args[0], ast.Constant) and not str(dec.args[0].value).strip()):
                                test_findings.append(
                                    {
                                        "severity": "LOW",
                                        "code": "TEST-SKIP-NO-REASON",
                                        "file": rel_tf,
                                        "line": dec.lineno,
                                        "detail": f"Test '{node.name}' omitido sin motivo",
                                    }
                                )
            else:
                for lineno, line in enumerate(tf_text.splitlines(), start=1):
                    if re.search(
                        r"\bassertTrue\s*\(\s*true\s*\)|\bassertFalse\s*\(\s*false\s*\)|expect\s*\(\s*true\s*\)\.toBe\s*\(\s*true\s*\)",
                        line,
                    ):
                        test_findings.append(
                            {
                                "severity": "HIGH",
                                "code": "TEST-TAUTOLOGY",
                                "file": rel_tf,
                                "line": lineno,
                                "detail": "Aserción tautológica detectada",
                            }
                        )
                    elif re.match(r"^\s*@Disabled(?:\(\s*\"\"\s*\))?\s*$", line):
                        test_findings.append(
                            {
                                "severity": "LOW",
                                "code": "TEST-SKIP-NO-REASON",
                                "file": rel_tf,
                                "line": lineno,
                                "detail": "Test deshabilitado (@Disabled) sin motivo",
                            }
                        )
                if is_java_test:
                    test_findings.extend(_lint_java_empty_tests(tf_text, rel_tf))

    infra_findings.extend(_lint_docker_unpinned_images(root_resolved, skip_dirs))

    all_findings = [*spec_findings, *test_findings, *infra_findings]
    summary = {
        "high": sum(1 for f in all_findings if f["severity"] == "HIGH"),
        "medium": sum(1 for f in all_findings if f["severity"] == "MEDIUM"),
        "low": sum(1 for f in all_findings if f["severity"] == "LOW"),
    }
    return {
        "lint_version": "1.0",
        "spec_findings": spec_findings,
        "test_findings": test_findings,
        "infra_findings": infra_findings,
        "summary": summary,
    }


def format_lint_markdown(res: dict[str, object]) -> str:
    summary = res["summary"]  # type: ignore[assignment]
    lines = [
        "# Auditoría estática R-SDD (`rsdd lint`)",
        "",
        f"- Resumen: HIGH={summary['high']}, MEDIUM={summary['medium']}, LOW={summary['low']}",
    ]
    baseline = res.get("baseline")
    if isinstance(baseline, dict):
        lines.append(
            f"- Baseline (`{baseline['path']}`): heredados={baseline['inherited']}, nuevos={baseline['new']}, resueltos={baseline['resolved']}"
        )
        if int(baseline.get("resolved", 0)) > 0:
            lines.append(
                f"- Aviso: deuda reducida en {baseline['resolved']} hallazgo(s); ejecuta `rsdd lint --update-baseline {baseline['path']}` para bajar el trinquete."
            )
    lines.append("")
    all_items = [*res["spec_findings"], *res["test_findings"], *res.get("infra_findings", [])]  # type: ignore[index,misc]
    if not all_items:
        lines.append("- Sin hallazgos.")
    else:
        for item in all_items:
            lines.append(
                f"- [{item['severity']}] {item['code']} `{item['file']}:{item['line']}` — {item['detail']}"
            )
    return "\n".join(lines)


def lint_fingerprint(item: dict[str, object]) -> str:
    """Genera huella estable sin número de línea para el trinquete de lint."""
    return f"{item['code']}|{item['file']}|{item['detail']}"


def apply_lint_baseline(res: dict[str, object], baseline_path: Path) -> dict[str, object]:
    """Filtra hallazgos heredados según baseline JSON (trinquete estricto)."""
    if not baseline_path.is_file():
        raise FileNotFoundError(f"No existe el archivo baseline: {baseline_path}")
    data = json.loads(baseline_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("fingerprints"), dict):
        raise ValueError("Formato inválido de baseline JSON: falta objeto 'fingerprints'")

    remaining: Counter[str] = Counter()
    for fp, count in data["fingerprints"].items():
        remaining[str(fp)] = int(count)

    new_spec: list[dict[str, object]] = []
    new_test: list[dict[str, object]] = []
    new_infra: list[dict[str, object]] = []
    inherited = 0
    for item in res["spec_findings"]:  # type: ignore[index]
        fp = lint_fingerprint(item)
        if remaining[fp] > 0:
            remaining[fp] -= 1
            inherited += 1
        else:
            new_spec.append(item)
    for item in res["test_findings"]:  # type: ignore[index]
        fp = lint_fingerprint(item)
        if remaining[fp] > 0:
            remaining[fp] -= 1
            inherited += 1
        else:
            new_test.append(item)
    for item in res.get("infra_findings", []):  # type: ignore[attr-defined]
        fp = lint_fingerprint(item)
        if remaining[fp] > 0:
            remaining[fp] -= 1
            inherited += 1
        else:
            new_infra.append(item)

    new_all = [*new_spec, *new_test, *new_infra]
    resolved = sum(remaining.values())
    return {
        "lint_version": res.get("lint_version", "1.0"),
        "spec_findings": new_spec,
        "test_findings": new_test,
        "infra_findings": new_infra,
        "summary": {
            "high": sum(1 for f in new_all if f["severity"] == "HIGH"),
            "medium": sum(1 for f in new_all if f["severity"] == "MEDIUM"),
            "low": sum(1 for f in new_all if f["severity"] == "LOW"),
        },
        "baseline": {
            "path": str(baseline_path),
            "inherited": inherited,
            "new": len(new_all),
            "resolved": resolved,
        },
    }


def update_lint_baseline(res: dict[str, object], baseline_path: Path) -> dict[str, object]:
    """Crea o actualiza el baseline JSON; rechaza subidas de deuda."""
    all_items = [*res["spec_findings"], *res["test_findings"], *res.get("infra_findings", [])]  # type: ignore[index,misc]
    curr_counts = Counter(lint_fingerprint(item) for item in all_items)
    resolved = 0
    if baseline_path.is_file():
        checked = apply_lint_baseline(res, baseline_path)
        base_info = checked["baseline"]  # type: ignore[assignment]
        if int(base_info["new"]) > 0:
            raise ValueError(
                f"No se puede actualizar baseline: hay {base_info['new']} hallazgo(s) nuevo(s) (trinquete)"
            )
        resolved = int(base_info["resolved"])

    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "baseline_version": "1.0",
        "fingerprints": dict(sorted(curr_counts.items())),
    }
    baseline_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return {
        "updated": True,
        "path": str(baseline_path),
        "total": sum(curr_counts.values()),
        "resolved": resolved,
    }


def detect_stack(root: Path) -> dict[str, object]:
    """Detecta stacks, gestores, linters, CI y puertas Capa 1 sugeridas en solo lectura."""
    stacks: list[str] = []
    package_managers: list[str] = []
    linters: list[str] = []
    ci: list[str] = []
    suggested_gates: list[dict[str, str]] = []

    def _add_unique(lst: list[str], value: str) -> None:
        if value not in lst:
            lst.append(value)

    def _add_gate(gate: str, command: str) -> None:
        if not any(g["gate"] == gate and g["command"] == command for g in suggested_gates):
            suggested_gates.append({"gate": gate, "command": command})

    pyproject = root / "pyproject.toml"
    has_python = pyproject.is_file() or (root / "requirements.txt").is_file() or (root / "setup.py").is_file()
    if has_python:
        _add_unique(stacks, "python")
        if (root / "uv.lock").is_file():
            _add_unique(package_managers, "uv")
        elif (root / "poetry.lock").is_file():
            _add_unique(package_managers, "poetry")
        elif (root / "Pipfile.lock").is_file():
            _add_unique(package_managers, "pipenv")
        else:
            _add_unique(package_managers, "pip")

        py_txt = pyproject.read_text(encoding="utf-8", errors="replace") if pyproject.is_file() else ""
        if (root / "ruff.toml").is_file() or (root / ".ruff.toml").is_file() or "[tool.ruff]" in py_txt:
            _add_unique(linters, "ruff")
            _add_gate("Lint", "ruff check .")
        if "[tool.mypy]" in py_txt or (root / "mypy.ini").is_file():
            _add_gate("Tipado", "mypy .")
        elif "[tool.pyright]" in py_txt or (root / "pyrightconfig.json").is_file():
            _add_gate("Tipado", "pyright")
        if (root / "pytest.ini").is_file() or "[tool.pytest" in py_txt or "pytest" in py_txt:
            _add_gate("Tests", "pytest")
        else:
            _add_gate("Tests", "python -m unittest discover")
        if "pip-audit" in py_txt:
            _add_gate("Seguridad Python", "pip-audit")

    pkg_json = root / "package.json"
    tsconfig = root / "tsconfig.json"
    if pkg_json.is_file() or tsconfig.is_file():
        _add_unique(stacks, "node")
        if tsconfig.is_file():
            _add_unique(stacks, "typescript")
            _add_gate("Tipado", "npx tsc --noEmit")
        if (root / "pnpm-lock.yaml").is_file():
            pm = "pnpm"
        elif (root / "yarn.lock").is_file():
            pm = "yarn"
        elif (root / "bun.lock").is_file() or (root / "bun.lockb").is_file():
            pm = "bun"
        else:
            pm = "npm"
        _add_unique(package_managers, pm)

        if (root / ".oxlintrc.json").is_file() or any(root.glob("oxlint.config.*")):
            _add_unique(linters, "oxlint")
            _add_gate("Lint", "npx oxlint")
        elif any(root.glob("eslint.config.*")) or any(root.glob(".eslintrc*")):
            _add_unique(linters, "eslint")
            _add_gate("Lint", "npx eslint .")

        if pkg_json.is_file():
            try:
                pkg_data = json.loads(pkg_json.read_text(encoding="utf-8"))
                scripts = pkg_data.get("scripts") if isinstance(pkg_data, dict) else None
                test_cmd = scripts.get("test") if isinstance(scripts, dict) else None
                if isinstance(test_cmd, str) and test_cmd.strip() and "no test specified" not in test_cmd:
                    _add_gate("Tests", f"{pm} test")
            except (OSError, json.JSONDecodeError):
                pass

    pom_xml = root / "pom.xml"
    if pom_xml.is_file():
        _add_unique(stacks, "java-maven")
        _add_unique(package_managers, "maven")
        has_wrapper = (root / "mvnw").is_file() or (root / "mvnw.cmd").is_file()
        mvn_cmd = "./mvnw" if has_wrapper else "mvn"
        pom_txt = pom_xml.read_text(encoding="utf-8", errors="replace").lower()
        _add_gate("Tests", f"{mvn_cmd} test")
        if "maven-failsafe-plugin" in pom_txt or "testcontainers" in pom_txt:
            _add_gate("Integración", f"{mvn_cmd} verify")
        if "archunit" in pom_txt:
            _add_gate("Arquitectura", f"{mvn_cmd} test")
        if "maven-checkstyle-plugin" in pom_txt:
            _add_unique(linters, "checkstyle")
            _add_gate("Lint", f"{mvn_cmd} checkstyle:check")
        if "spotbugs-maven-plugin" in pom_txt:
            _add_unique(linters, "spotbugs")
            _add_gate("Lint", f"{mvn_cmd} spotbugs:check")
        if "spotless-maven-plugin" in pom_txt:
            _add_unique(linters, "spotless")
            _add_gate("Lint", f"{mvn_cmd} spotless:check")

    if (root / "build.gradle").is_file() or (root / "build.gradle.kts").is_file():
        _add_unique(stacks, "java-gradle")
        _add_unique(package_managers, "gradle")
        _add_gate("Tests", "./gradlew test")

    if (root / "go.mod").is_file():
        _add_unique(stacks, "go")
        _add_unique(package_managers, "go")
        _add_gate("Tests", "go test ./...")
        if any((root / f).is_file() for f in (".golangci.yml", ".golangci.yaml", ".golangci.toml")):
            _add_unique(linters, "golangci-lint")
            _add_gate("Lint", "golangci-lint run")

    if (root / "Cargo.toml").is_file():
        _add_unique(stacks, "rust")
        _add_unique(package_managers, "cargo")
        _add_gate("Tests", "cargo test")
        _add_gate("Lint", "cargo clippy -- -D warnings")

    compose_files = [
        p
        for pat in ("docker-compose*.yml", "docker-compose*.yaml", "compose*.yml", "compose*.yaml")
        for p in root.glob(pat)
        if p.is_file()
    ]
    has_dockerfile = (
        (root / "Dockerfile").is_file()
        or any(p.is_file() for p in root.glob("Dockerfile.*"))
        or any(p.is_file() for p in root.glob("*.dockerfile"))
    )
    if compose_files or has_dockerfile:
        _add_unique(stacks, "docker")
        if compose_files:
            if (root / ".env.example").is_file():
                _add_gate("Docker Compose", "docker compose --env-file .env.example config -q")
            else:
                _add_gate("Docker Compose", "docker compose config -q")
        _add_gate("Seguridad contenedores", "trivy config .")

    wf_dir = root / ".github" / "workflows"
    if wf_dir.is_dir() and (any(wf_dir.glob("*.yml")) or any(wf_dir.glob("*.yaml"))):
        _add_unique(ci, "github-actions")
    if (root / ".gitlab-ci.yml").is_file():
        _add_unique(ci, "gitlab-ci")
    if (root / "Jenkinsfile").is_file():
        _add_unique(ci, "jenkins")
    if (root / ".circleci" / "config.yml").is_file():
        _add_unique(ci, "circleci")

    _add_gate(
        "Estructura R-SDD",
        "python scripts/rsdd_check.py --spec-dir spec --strict --check-links"
        if (root / "scripts" / "rsdd_check.py").is_file()
        else "rsdd check --strict --check-links",
    )

    return {
        "detect_version": "1.0",
        "root": str(root),
        "stacks": stacks,
        "package_managers": package_managers,
        "linters": linters,
        "ci": ci,
        "suggested_gates": suggested_gates,
    }


def format_detect_markdown(info: dict[str, object]) -> str:
    lines = [
        "# Detección de stack R-SDD (`rsdd detect`)",
        "",
        f"- **Raíz**: `{info['root']}`",
        f"- **Stacks**: {', '.join(info['stacks']) or 'ninguno detectado'}",  # type: ignore[arg-type]
        f"- **Gestores**: {', '.join(info['package_managers']) or 'ninguno'}",  # type: ignore[arg-type]
        f"- **Linters**: {', '.join(info['linters']) or 'ninguno'}",  # type: ignore[arg-type]
        f"- **CI**: {', '.join(info['ci']) or 'ninguna'}",  # type: ignore[arg-type]
        "",
        "## Puertas Capa 1 sugeridas para `spec/CONSTITUTION.md`",
        "",
        "| Puerta | Comando sugerido |",
        "|---|---|",
    ]
    for g in info["suggested_gates"]:  # type: ignore[attr-defined]
        lines.append(f"| {g['gate']} | `{g['command']}` |")
    return "\n".join(lines)


def _match_scope_pattern(rel_path: str, pattern: str) -> bool:
    norm_path = rel_path.replace("\\", "/").lstrip("./")
    norm_pat = pattern.replace("\\", "/").lstrip("./")
    if norm_pat.endswith("/"):
        return norm_path.startswith(norm_pat)
    if norm_pat.endswith("/**"):
        prefix = norm_pat[:-3]
        return norm_path == prefix or norm_path.startswith(prefix + "/")
    return fnmatch.fnmatch(norm_path, norm_pat)


def _is_spec_drift_path(rel_path: str, change_id: str) -> bool:
    norm = rel_path.replace("\\", "/").lstrip("./")
    if norm.startswith("spec/specs/"):
        return True
    prefix = f"spec/changes/{change_id}/"
    return (
        norm == f"{prefix}proposal.md"
        or norm == f"{prefix}design.md"
        or norm.startswith(f"{prefix}specs/")
    )


def _strip_state_sync_managed_parts(state_text: str) -> str:
    """Normaliza las únicas regiones que `rsdd state sync` gestiona automáticamente."""
    norm = state_text.replace("\r\n", "\n")
    norm = re.sub(r"^Última actualización:[^\n]*$", "Última actualización: <SYNC>", norm, count=1, flags=re.MULTILINE)
    norm = re.sub(
        r"^Última sincronización de specs:[^\n]*$",
        "Última sincronización de specs: <SYNC>",
        norm,
        count=1,
        flags=re.MULTILINE,
    )
    norm = re.sub(
        r"(^##\s+1\.\s+Cambios activos[^\n]*\n).*?(?=^##\s|\Z)",
        r"\1<SYNC_SEC1>\n",
        norm,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    return norm.strip()


def _is_state_only_sync_change(repo_root: Path, spec_dir: Path, state_rel: str) -> bool:
    """Devuelve True solo si STATE.md está en sync y no altera secciones humanas (## 2..## 6) respecto a HEAD."""
    state_file = spec_dir / "STATE.md"
    if not state_file.is_file():
        return False
    try:
        if not bool(sync_state(spec_dir, check_only=True).get("in_sync")):
            return False
    except (OSError, FileNotFoundError):
        return False

    try:
        head_res = subprocess.run(
            ["git", "-C", str(repo_root), "show", f"HEAD:{state_rel}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
        if head_res.returncode == 0:
            current_text = rsdd_check.read(state_file)
            return _strip_state_sync_managed_parts(head_res.stdout) == _strip_state_sync_managed_parts(current_text)
    except (OSError, subprocess.SubprocessError):
        pass
    return True


_APPROVAL_SECTION_RE = re.compile(
    r"(^##\s+8\.\s+Aprobaci[óo]n[^\n]*\n)(.*?)(?=^##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
_APPROVAL_BULLET_RE = re.compile(
    r"^\s*-\s*(?:Aprobado por|Approved by|Fecha|Date|Nivel|Level)\s*:",
    re.IGNORECASE,
)
_APPROVAL_FORBIDDEN_FIELD_RE = re.compile(
    r"(?:Estado|Rutas permitidas|Contratos de solo lectura|Comandos permitidos|Red(?:\s*\(opcional\))?|Network(?:\s*\(opcional\))?|Padre(?:\s*\(opcional\))?|Parent(?:\s*\(opcional\))?)\s*:",
    re.IGNORECASE,
)


def _is_valid_approval_section_body(body: str) -> bool:
    """Valida que ## 8. Aprobación contenga solo firma de aprobación y notas > sin contrabando normativo."""
    if AXIS_ROW_RE.search(body) or SECRET_LEAK_RE.search(body):
        return False
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(("|", "#")):
            return False
        if re.search(r"\b(?:Given|When|Then)\b", stripped):
            return False
        if _APPROVAL_FORBIDDEN_FIELD_RE.search(stripped):
            return False
        if stripped.startswith(">"):
            continue
        if _APPROVAL_BULLET_RE.match(line):
            continue
        return False
    return True


def _strip_proposal_approval_parts(proposal_text: str) -> str:
    """Normaliza únicamente el estado de aprobación y la sección ## 8. Aprobación."""
    norm = proposal_text.replace("\r\n", "\n")
    norm = re.sub(
        r"\bEstado:\s*(?:DRAFT|CLARIFYING|APPROVED)\b",
        "Estado: <STATUS>",
        norm,
        count=1,
    )
    norm = _APPROVAL_SECTION_RE.sub(r"\1<APPROVAL>\n", norm, count=1)
    return norm.strip()


def _is_proposal_only_approval_change(
    repo_root: Path,
    proposal_rel: str,
    base: str,
    head: str,
) -> bool:
    """Devuelve True solo si el diff en proposal.md es aprobación Paso 6 (DRAFT|CLARIFYING -> APPROVED + ## 8)."""
    before_ref = base or "HEAD"
    try:
        before_res = subprocess.run(
            ["git", "-C", str(repo_root), "show", f"{before_ref}:{proposal_rel}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
        if before_res.returncode != 0:
            return False
        before_text = before_res.stdout

        if base:
            after_res = subprocess.run(
                ["git", "-C", str(repo_root), "show", f"{head}:{proposal_rel}"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=5,
                check=False,
            )
            if after_res.returncode != 0:
                return False
            after_text = after_res.stdout
        else:
            prop_path = repo_root / proposal_rel
            if not prop_path.is_file():
                return False
            after_text = rsdd_check.read(prop_path)
    except (OSError, subprocess.SubprocessError):
        return False

    before_m = rsdd_check.STATUS.search(before_text)
    after_m = rsdd_check.STATUS.search(after_text)
    before_status = before_m.group(1) if before_m else ""
    after_status = after_m.group(1) if after_m else ""
    if before_status not in ("DRAFT", "CLARIFYING") or after_status != "APPROVED":
        return False

    approval_m = _APPROVAL_SECTION_RE.search(after_text.replace("\r\n", "\n"))
    if approval_m and not _is_valid_approval_section_body(approval_m.group(2)):
        return False

    return _strip_proposal_approval_parts(before_text) == _strip_proposal_approval_parts(after_text)


def check_diff_scope(
    spec_dir: Path,
    change_id: str,
    *,
    base: str = "",
    head: str = "HEAD",
    files: list[str] | None = None,
    allow_spec_drift: bool = False,
    allow_state_sync: bool = True,
    allow_approval_transition: bool = True,
) -> dict[str, object]:
    """Verifica determinísticamente si los archivos tocados respetan scope y solo lectura."""
    manifest = export_change_manifest(spec_dir, change_id)
    scope = manifest["scope"]  # type: ignore[assignment]
    allowed: list[str] = list(scope.get("allowed_paths", []))  # type: ignore[call-overload]
    read_only: list[str] = list(scope.get("read_only_contracts", []))  # type: ignore[call-overload]

    repo_root = spec_dir.parent
    checked_files: list[str] = []
    if files is not None:
        checked_files = [f.replace("\\", "/").strip() for f in files if f.strip()]
    else:
        try:
            if base:
                cmd = ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "diff", "--name-only", "-z", f"{base}..{head}"]
                out = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    check=False,
                    timeout=5,
                )
                if out.returncode == 0:
                    checked_files = [p.replace("\\", "/") for p in out.stdout.split("\0") if p]
            else:
                out = subprocess.run(
                    ["git", "-C", str(repo_root), "-c", "core.quotepath=false", "status", "--porcelain", "-z", "-uall"],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    check=False,
                    timeout=5,
                )
                if out.returncode == 0:
                    tokens = out.stdout.split("\0")
                    idx = 0
                    while idx < len(tokens):
                        raw = tokens[idx]
                        idx += 1
                        if len(raw) <= 3:
                            continue
                        status_xy = raw[:2]
                        path_part = raw[3:].replace("\\", "/")
                        if path_part:
                            checked_files.append(path_part)
                        if "R" in status_xy or "C" in status_xy:
                            idx += 1
        except (OSError, subprocess.SubprocessError):
            checked_files = []

    try:
        state_rel = (spec_dir / "STATE.md").resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        state_rel = "spec/STATE.md"
    try:
        proposal_rel = (spec_dir / "changes" / change_id / "proposal.md").resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        proposal_rel = f"spec/changes/{change_id}/proposal.md"
    state_synced_cache: bool | None = None
    proposal_approval_cache: bool | None = None

    violations: list[dict[str, str]] = []
    for fpath in checked_files:
        if fpath.startswith("spec/archive/"):
            violations.append({
                "code": "SPEC-ARCHIVE-READONLY",
                "file": fpath,
                "reason": "Prohibido modificar spec/archive/ (solo lectura)",
            })
            continue
        if any(_match_scope_pattern(fpath, pat) for pat in read_only):
            violations.append({
                "code": "CONTRACT-READONLY",
                "file": fpath,
                "reason": "Modifica contrato de solo lectura (scope.read_only_contracts)",
            })
            continue
        if not allow_spec_drift and _is_spec_drift_path(fpath, change_id):
            if allow_approval_transition and fpath == proposal_rel:
                if proposal_approval_cache is None:
                    proposal_approval_cache = _is_proposal_only_approval_change(
                        repo_root, proposal_rel, base, head
                    )
                if proposal_approval_cache:
                    continue
            violations.append({
                "code": "SPEC-DRIFT-DURING-BUILD",
                "file": fpath,
                "reason": "Deriva de spec durante implementación: prohibido alterar spec/specs/ o proposal/design/deltas aprobados sin reescalado",
            })
            continue
        if allowed and not any(_match_scope_pattern(fpath, pat) for pat in allowed):
            if allow_state_sync and fpath == state_rel:
                if state_synced_cache is None:
                    state_synced_cache = _is_state_only_sync_change(repo_root, spec_dir, state_rel)
                if state_synced_cache:
                    continue
            if allow_approval_transition and fpath == proposal_rel:
                if proposal_approval_cache is None:
                    proposal_approval_cache = _is_proposal_only_approval_change(
                        repo_root, proposal_rel, base, head
                    )
                if proposal_approval_cache:
                    continue
            violations.append({
                "code": "OUT-OF-SCOPE",
                "file": fpath,
                "reason": "Archivo fuera de scope.allowed_paths",
            })

    return {
        "compliant": len(violations) == 0,
        "change_id": change_id,
        "checked_files": checked_files,
        "violations": violations,
    }


ADVERSARIAL_REVIEW_QUESTIONS = [
    "¿Existe algún comportamiento implementado que no esté respaldado por un requisito o escenario en los deltas?",
    "¿Alguno de los tests añadidos podría pasar en verde aunque el requisito real falle (verde falso o mock excesivo)?",
    "¿Se respetaron `scope.allowed_paths`, `scope.read_only_contracts` y la prohibición de editar `spec/archive/`?",
    "¿Apareció algún riesgo no declarado (`B=2`, `E=2`, seguridad, migración) que exija reescalado?",
    "¿Cumple el cambio todas las reglas OBLIGATORIO de `spec/CONSTITUTION.md`?",
    "¿Puede fallar cada criterio de aceptación bajo una condición concreta y reproducible (regla de falsabilidad), o existe algún criterio o check decorativo que nunca podría fallar?",
]

SCOPED_SECURITY_CHECKLIST = [
    "Autorización y límites de acceso: ¿el diff valida permisos/propiedad de recursos y evita acceso cruzado (IDOR)?",
    "Validación de entradas y límites: ¿se validan tipos, rangos, tamaños y caracteres especiales en las fronteras tocadas?",
    "Fugas en logs, errores o respuestas: ¿se evita exponer secretos, tokens, PII o trazas internas en salidas/logs?",
    "Integraciones externas y SSRF: ¿las llamadas a red/webhooks/URLs de usuario tienen validación de destino y timeouts?",
    "Estado, concurrencia e idempotencia: ¿las escrituras o transiciones de estado del diff son seguras ante reintentos o concurrencia?",
]

REPAIR_BRIEF_TEMPLATE: dict[str, object] = {
    "verdicts": ["accept", "revise", "block"],
    "required_fields": [
        "verdict",
        "evidence",
        "why_it_matters",
        "required_change",
        "suggested_steps",
        "post_fix_verification",
    ],
}


def build_review_pack(
    spec_dir: Path,
    change_id: str,
    *,
    base: str = "",
    head: str = "HEAD",
    files: list[str] | None = None,
) -> dict[str, object]:
    """Compila paquete adversarial de contexto limpio para Capa 3 (revisión independiente)."""
    manifest = export_change_manifest(spec_dir, change_id)
    const_rules: list[str] = []
    const_file = spec_dir / "CONSTITUTION.md"
    if const_file.is_file():
        in_obligatorio = False
        for line in rsdd_check.read(const_file).splitlines():
            st = line.strip()
            if st.startswith("### OBLIGATORIO"):
                in_obligatorio = True
                continue
            if st.startswith("### ") or st.startswith("## "):
                in_obligatorio = False
                continue
            if in_obligatorio and st.startswith("- "):
                const_rules.append(st[2:].strip())

    checklist: list[dict[str, str]] = []
    domains = manifest["domains"]  # type: ignore[assignment]
    for dom, ddata in domains.items():  # type: ignore[union-attr]
        for item in ddata.get("added", []):
            checklist.append({"id": str(item["id"]), "kind": f"ADDED ({dom})", "detail": str(item["title"]), "verdict": "PENDING"})
        for item in ddata.get("modified", []):
            checklist.append({"id": str(item["id"]), "kind": f"MODIFIED ({dom})", "detail": str(item["title"]), "verdict": "PENDING"})
        for item in ddata.get("removed", []):
            checklist.append({"id": str(item["id"]), "kind": f"REMOVED ({dom})", "detail": str(item.get("reason", "")), "verdict": "PENDING"})
    for idx, crit in enumerate(manifest.get("acceptance_criteria", []), start=1):  # type: ignore[arg-type]
        checklist.append({"id": f"AC-{idx:02d}", "kind": "Criterio de aceptación", "detail": str(crit).splitlines()[0], "verdict": "PENDING"})

    eff_base = base or str(manifest.get("git_base") or "")
    if base or head != "HEAD":
        diff_hash = _compute_diff_hash(spec_dir.parent, eff_base, head) if eff_base else "N/A"
    elif eff_base:
        diff_hash = _compute_working_tree_hash(spec_dir.parent, eff_base, files=files)
    else:
        diff_hash = "N/A"
    scope_check = check_diff_scope(spec_dir, change_id, base=base, head=head, files=files)
    axes = manifest.get("axes") or {}
    exposure = int(axes.get("e", 0)) if isinstance(axes, dict) else 0
    security_checklist = list(SCOPED_SECURITY_CHECKLIST) if exposure >= 1 else []

    return {
        "review_pack_version": "1.1",
        "change_id": change_id,
        "level": manifest["level"],
        "exposure": exposure,
        "objective": manifest["objective"],
        "scope": manifest["scope"],
        "out_of_scope": manifest["out_of_scope"],
        "diff_hash": diff_hash,
        "scope_check": scope_check,
        "constitution_rules": const_rules,
        "checklist": checklist,
        "adversarial_questions": list(ADVERSARIAL_REVIEW_QUESTIONS),
        "security_checklist": security_checklist,
        "repair_brief_template": dict(REPAIR_BRIEF_TEMPLATE),
    }


def format_review_pack_markdown(pack: dict[str, object]) -> str:
    sc = pack["scope_check"]  # type: ignore[assignment]
    lines = [
        f"# REVIEW PACK (Capa 3 — Contexto limpio) — `{pack['change_id']}`",
        "",
        f"- **Nivel**: {pack['level']}",
        f"- **Exposición (eje E)**: {pack.get('exposure', 0)}",
        f"- **Diff hash**: {pack['diff_hash']}",
        f"- **Control de alcance (`check-scope`)**: {'CONFORME' if sc['compliant'] else 'VIOLACIONES DETECTADAS'}",
        "",
        "## 1. Objetivo y fuera de alcance",
        "",
        str(pack["objective"] or "Sin objetivo."),
        "",
        "### Fuera de alcance",
        "",
        *([f"- {x}" for x in pack["out_of_scope"]] or ["- No especificado."]),  # type: ignore[union-attr]
        "",
        "## 2. Reglas obligatorias de `CONSTITUTION.md`",
        "",
        *([f"- {r}" for r in pack["constitution_rules"]] or ["- Ninguna."]),  # type: ignore[union-attr]
        "",
        "## 3. Checklist criterio por criterio",
        "",
        "| ID | Tipo | Detalle | Veredicto (`PASS`/`FAIL`) | Evidencia |",
        "|---|---|---|---|---|",
    ]
    for row in pack["checklist"]:  # type: ignore[attr-defined]
        lines.append(f"| {row['id']} | {row['kind']} | {row['detail']} | {row['verdict']} | |")
    lines.extend(["", "## 4. Preguntas adversariales obligatorias", ""])
    for idx, q in enumerate(pack["adversarial_questions"], start=1):  # type: ignore[arg-type]
        lines.append(f"{idx}. {q}")
    lines.extend(["", "## 5. Checklist de seguridad acotada al diff", ""])
    sec_items = pack.get("security_checklist") or []
    if sec_items:
        for item in sec_items:  # type: ignore[attr-defined]
            lines.append(f"- [ ] {item}")
    else:
        lines.append("- No aplica (eje E = 0).")
    lines.extend(
        [
            "",
            "## 6. Veredicto e Implementation Repair Brief",
            "",
            "- **Veredicto**: `accept` | `revise` | `block`",
            "- **Nota**: si el veredicto es `revise` o `block`, redacta debajo un *Implementation Repair Brief* ordenado, acotado y ejecutable en una sesión limpia sin este chat:",
            "",
            "### Implementation Repair Brief (solo si `revise` o `block`)",
            "",
            "1. **[H01] [Severidad] [Criterio]**:",
            "   - **Evidencia**: archivo:línea, comando o salida reproducible.",
            "   - **Por qué importa**: impacto funcional, de contrato o de riesgo.",
            "   - **Cambio requerido**: qué debe cambiar exactamente (sin salir del alcance).",
            "   - **Pasos sugeridos**: lista corta y ordenada.",
            "   - **Verificación tras el fix**: comando o test concreto que debe pasar en verde.",
        ]
    )
    return "\n".join(lines)


def ready_check(
    spec_dir: Path,
    change_id: str,
    *,
    root: Path | None = None,
) -> rsdd_check.Report:
    """Comprueba si un cambio en spec/changes/<id> está listo para Paso 7 (Implementar)."""
    repo_root = root if root is not None else spec_dir.parent
    report = rsdd_check.Report()
    change_dir = spec_dir / "changes" / change_id
    if not change_dir.is_dir():
        report.error(f"No existe el cambio {change_dir}")
        return report

    proposal = change_dir / "proposal.md"
    if not proposal.is_file():
        report.error(f"{change_id}: falta proposal.md")
        return report

    rsdd_check.check_proposal(change_dir, report)
    prop_text = rsdd_check.read(proposal)
    status_m = rsdd_check.STATUS.search(prop_text)
    status = status_m.group(1) if status_m else None
    level_m = rsdd_check.LEVEL_ROW.search(prop_text)
    level = int(level_m.group(1)) if level_m else 0

    if level >= 2 and status != "APPROVED":
        report.error(
            f"{change_id}/proposal.md: Nivel {level} requiere Estado: APPROVED antes de implementar (actual: {status or 'ninguno'})"
        )

    questions = rsdd_check.section(prop_text, "Preguntas abiertas")
    if questions and ("[Pendiente]" in questions or re.search(r"-\s*\[ \]", questions)):
        if status != "APPROVED":
            report.error(f"{change_id}/proposal.md: quedan preguntas abiertas")

    por_que = (rsdd_check.section(prop_text, "Por qué") or "").strip()
    if not por_que or "[Contexto breve" in por_que:
        report.error(f"{change_id}/proposal.md: falta contexto concreto en '## 1. Por qué'")

    criterios = (rsdd_check.section(prop_text, "Criterios de aceptación") or "").strip()
    if (
        not criterios
        or any(tok not in criterios for tok in ("Given", "When", "Then"))
        or any(ph in criterios for ph in ("[nombre]", "Given [...]", "When [...]", "Then [...]"))
    ):
        report.error(
            f"{change_id}/proposal.md: '## 5. Criterios de aceptación' incompleto o con placeholders Given/When/Then"
        )

    fuera = (rsdd_check.section(prop_text, "Fuera de alcance") or "").strip()
    if not fuera or "[Qué queda" in fuera:
        report.error(f"{change_id}/proposal.md: falta contenido concreto en '## 6. Fuera de alcance'")

    parent_id = rsdd_check.parse_proposal_parent(prop_text)
    if parent_id:
        if parent_id == change_id:
            report.error(f"{change_id}/proposal.md: Padre '{parent_id}' no puede apuntar a sí mismo")
        elif (spec_dir / "archive" / parent_id).is_dir():
            report.error(f"{change_id}/proposal.md: Padre '{parent_id}' ya está archivado en spec/archive/")
        elif not (spec_dir / "changes" / parent_id).is_dir() and not rsdd_check._epic_exists(spec_dir, parent_id):
            report.error(f"{change_id}/proposal.md: Padre '{parent_id}' no existe en spec/changes/ ni en spec/product/epics/")
        else:
            visited = {change_id}
            curr: str | None = parent_id
            while curr and (spec_dir / "changes" / curr).is_dir():
                if curr in visited:
                    report.error(f"{change_id}/proposal.md: ciclo detectado en jerarquía Padre ('{curr}')")
                    break
                visited.add(curr)
                curr_prop = spec_dir / "changes" / curr / "proposal.md"
                curr = rsdd_check.parse_proposal_parent(rsdd_check.read(curr_prop)) if curr_prop.is_file() else None

    delta_ids = rsdd_check.check_deltas(spec_dir, change_dir, report)
    specs_dir = change_dir / "specs"
    if specs_dir.is_dir():
        own_added: dict[str, set[str]] = {}
        for df in sorted(specs_dir.glob("*/spec.md")):
            parsed_own = rsdd_check.parse_delta_ids(rsdd_check.read(df))
            if parsed_own["added"]:
                own_added[df.parent.name] = set(parsed_own["added"])
        if own_added:
            changes_dir = spec_dir / "changes"
            for other in sorted(p for p in changes_dir.iterdir() if p.is_dir()):
                if other.name == change_id or other.name.startswith((".", "_")):
                    continue
                other_specs = other / "specs"
                if not other_specs.is_dir():
                    continue
                for dom, added_set in own_added.items():
                    other_df = other_specs / dom / "spec.md"
                    if not other_df.is_file():
                        continue
                    other_added = set(rsdd_check.parse_delta_ids(rsdd_check.read(other_df))["added"])
                    for req_id in sorted(added_set & other_added):
                        report.error(
                            f"{change_id}: colisión ADDED '{req_id}' en dominio '{dom}' con el cambio activo '{other.name}'"
                        )

    tasks_file = change_dir / "tasks.md"
    if not tasks_file.is_file():
        report.error(f"{change_id}: falta tasks.md")
    else:
        rsdd_check.check_tasks(change_dir, report)
        tasks_text = rsdd_check.read(tasks_file)
        task_count = len(rsdd_check.TASK_LINE.findall(tasks_text))
        if task_count == 0:
            report.error(f"{change_id}/tasks.md: no se detectan tareas atómicas 'T01...'")
        elif task_count > 15:
            report.warn(
                f"{change_id}/tasks.md: {task_count} tareas (>15 según ART-NF03); considera dividir con 'parent:'"
            )
        for req_id in delta_ids:
            if req_id not in tasks_text:
                report.error(
                    f"{change_id}/tasks.md: requisito delta '{req_id}' sin tarea asociada en Cubre:"
                )

    design_file = change_dir / "design.md"
    if level >= 2 and design_file.is_file():
        design_text = rsdd_check.read(design_file)
        if "[Arquitectura" in design_text or "[Componente 1]" in design_text:
            report.warn(f"{change_id}/design.md: contiene placeholders de plantilla sin completar")

    for md_file in sorted(change_dir.rglob("*.md")):
        try:
            rel_md = md_file.relative_to(repo_root).as_posix()
        except ValueError:
            rel_md = md_file.name
        for lineno, line in enumerate(rsdd_check.read(md_file).splitlines(), start=1):
            if SECRET_LEAK_RE.search(line):
                report.error(
                    f"{rel_md}:{lineno}: posible secreto o credencial detectado (SPEC-SECRET-LEAK, INV-04)"
                )

    if specs_dir.is_dir():
        for sf in sorted(specs_dir.glob("*/spec.md")):
            try:
                rel_sf = sf.relative_to(repo_root).as_posix()
            except ValueError:
                rel_sf = str(sf)
            in_fence = False
            for lineno, line in enumerate(rsdd_check.read(sf).splitlines(), start=1):
                stripped = line.strip()
                if stripped.startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                scen_m = re.match(r"^\s*-\s*(Given|When|Then)\s+(.*)$", line)
                if scen_m:
                    val = scen_m.group(2).strip()
                    if (
                        len(val) < 6
                        or val.lower() in ("todo", "tbd", "...", "xxx")
                        or (val.startswith("[") and val.endswith("]"))
                    ):
                        report.error(
                            f"{rel_sf}:{lineno}: cláusula '{scen_m.group(1)}' vacía o trivial (SPEC-TRIVIAL-SCENARIO): '{val}'"
                        )
                if (stripped.startswith("Descripción:") or (scen_m and scen_m.group(1) == "Then")) and AMBIGUOUS_SPEC_RE.search(line):
                    if not re.search(r"(\d|<|>|%|\bms\b)", line, re.IGNORECASE):
                        report.warn(
                            f"{rel_sf}:{lineno}: término ambiguo sin umbral numérico (SPEC-AMBIGUOUS-TERM)"
                        )

    return report
