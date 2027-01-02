#!/usr/bin/env python3
"""CLI ligera opcional de R-SDD Toolkit (solo biblioteca estándar Python).

Subcomandos:
    init                Inicializa una estructura R-SDD (minimal|standard|full)
    check               Delega en scripts/rsdd_check.py
    classify            Calcula nivel de riesgo A-E y override B=2/E=2
    change new          Crea un cambio autonumerado NNN-slug
    change ready-check  Comprueba si un cambio está listo para el Paso 7
    change close-check  Comprueba si un cambio está listo para el Paso 9
    status              Muestra un resumen rápido del estado en /spec
"""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import re
import shutil
import site
import subprocess
import sys
import sysconfig
from datetime import date
from pathlib import Path

CLI_DIR = Path(__file__).resolve().parent


def _candidate_data_roots() -> list[Path]:
    local_root = CLI_DIR.parents[2]
    raw_candidates: list[Path] = [
        local_root,
        local_root / "rsdd" / "_data",
        local_root / "share" / "rsdd",
    ]
    data_path = sysconfig.get_path("data")
    if data_path:
        raw_candidates.append(Path(data_path) / "share" / "rsdd")
    raw_candidates.append(Path(sys.prefix) / "share" / "rsdd")
    if site.USER_BASE:
        raw_candidates.append(Path(site.USER_BASE) / "share" / "rsdd")
    raw_candidates.append(Path(sys.base_prefix) / "share" / "rsdd")
    seen: set[Path] = set()
    candidates: list[Path] = []
    for cand in raw_candidates:
        if cand not in seen:
            seen.add(cand)
            candidates.append(cand)
    return candidates


def _resolve_repo_root() -> Path:
    candidates = _candidate_data_roots()
    for candidate in candidates:
        if (candidate / "templates").is_dir():
            return candidate
    return candidates[0]


def get_version() -> str:
    for candidate in _candidate_data_roots():
        version_file = candidate / "VERSION"
        if version_file.is_file():
            val = version_file.read_text(encoding="utf-8").strip()
            if val:
                return val
    try:
        return importlib.metadata.version("rsdd-cli")
    except importlib.metadata.PackageNotFoundError:
        return "1.0.0"


def _import_engine():
    sibling = (CLI_DIR / "rsdd_engine.py").resolve()
    for mod_name in ("rsdd_engine", "packs.toolkit.cli.rsdd_engine"):
        cached = sys.modules.get(mod_name)
        cached_file = getattr(cached, "__file__", None)
        if cached is not None and cached_file and Path(cached_file).resolve() == sibling:
            return cached
    if sibling.is_file():
        if __name__ == "__main__":
            sys.modules.setdefault("rsdd", sys.modules[__name__])
        spec = importlib.util.spec_from_file_location("rsdd_engine", sibling)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            sys.modules["rsdd_engine"] = mod
            spec.loader.exec_module(mod)
            return mod
    try:
        from packs.toolkit.cli import rsdd_engine  # type: ignore[import-not-found]

        return rsdd_engine
    except ImportError:
        if str(CLI_DIR) not in sys.path:
            sys.path.insert(0, str(CLI_DIR))
        import rsdd_engine  # noqa: E402

        return rsdd_engine


def _import_rsdd_check():
    cached = sys.modules.get("rsdd_check")
    if cached is not None and hasattr(cached, "check_base"):
        return cached
    for script_path in (
        CLI_DIR.parents[2] / "scripts" / "rsdd_check.py",
        REPO_ROOT / "scripts" / "rsdd_check.py",
    ):
        if script_path.is_file():
            spec = importlib.util.spec_from_file_location("rsdd_check", script_path)
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                sys.modules["rsdd_check"] = mod
                spec.loader.exec_module(mod)
                return mod
    try:
        from scripts import rsdd_check as pkg_check  # type: ignore[import-not-found]

        return pkg_check
    except ImportError:
        if str(SCRIPTS_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPTS_DIR))
        import rsdd_check as fallback_check  # noqa: E402

        return fallback_check


REPO_ROOT = _resolve_repo_root()
TEMPLATES_DIR = REPO_ROOT / "templates"
DELIVERY_TEMPLATES_DIR = REPO_ROOT / "packs" / "delivery" / "templates"
ADAPTERS_DIR = REPO_ROOT / "packs" / "toolkit" / "adapters"
SKILLS_DIR = REPO_ROOT / "packs" / "toolkit" / "skills"
SCRIPTS_DIR = REPO_ROOT / "scripts"

ADAPTER_SPECS: dict[str, tuple[str, str]] = {
    "claude": ("claude/CLAUDE.md", "CLAUDE.md"),
    "cursor": ("cursor/rsdd.mdc", ".cursor/rules/rsdd.mdc"),
    "copilot": ("copilot/copilot-instructions.md", ".github/copilot-instructions.md"),
    "antigravity": ("antigravity/SKILL.md", ".agent/skills/rsdd/SKILL.md"),
}

SKILL_NAMES = ("rsdd-bootstrap", "rsdd-propose", "rsdd-implement", "rsdd-review", "rsdd-close")

SKILL_ADAPTER_TARGETS: dict[str, str] = {
    "agents-skills": ".agents/skills",
    "claude-skills": ".claude/skills",
}

rsdd_check = _import_rsdd_check()

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CHANGE_NUM_PATTERN = re.compile(r"^(\d{3})-")
PENDING_TASK_PATTERN = re.compile(r"^\s*-\s*\[\s\]\s+T\d+\b", re.MULTILINE)

LEVEL_ARTIFACTS = {
    0: ["commit claro", "spec viva si cambia comportamiento"],
    1: ["proposal.md corto", "tasks.md", "criterios Given/When/Then", "log.md"],
    2: ["proposal.md", "design.md", "deltas en specs/", "tasks.md", "log.md", "evidence.md", "ADR si aplica"],
    3: ["todo lo de Nivel 2", "brief/PRD", "arquitectura", "ROADMAP.md", "troceado en Nivel 1-2"],
}


def classify_risk(a: int, b: int, c: int, d: int, e: int) -> dict[str, object]:
    """Calcula suma, nivel y artefactos activados a partir de los ejes A-E."""
    axes = {"A": a, "B": b, "C": c, "D": d, "E": e}
    for name, value in axes.items():
        if value not in (0, 1, 2):
            raise ValueError(f"El eje {name} debe ser 0, 1 o 2 (recibido: {value})")

    total = a + b + c + d + e
    if total <= 2:
        level = 0
    elif total <= 4:
        level = 1
    elif total <= 7:
        level = 2
    else:
        level = 3

    override = b == 2 or e == 2
    if override and level < 2:
        level = 2

    return {
        "total": total,
        "level": level,
        "override": override,
        "artifacts": LEVEL_ARTIFACTS[level],
    }


def _copy_if_needed(src: Path, dst: Path, force: bool, label: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and not force:
        print(f"  ! Se omite (ya existe): {label}")
        return
    shutil.copyfile(src, dst)
    print(f"  + {label}")


def _write_if_needed(dst: Path, content: str, force: bool, label: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and not force:
        print(f"  ! Se omite (ya existe): {label}")
        return
    dst.write_text(content, encoding="utf-8")
    print(f"  + {label}")


def init_project(
    target: Path,
    profile: str = "standard",
    packs: list[str] | None = None,
    force: bool = False,
    adapters: list[str] | None = None,
) -> int:
    """Inicializa una estructura R-SDD en target con el perfil y packs dados."""
    if profile not in ("minimal", "standard", "full"):
        print(f"ERROR: perfil inválido '{profile}'", file=sys.stderr)
        return 1
    if not TEMPLATES_DIR.is_dir():
        print(f"ERROR: no existe {TEMPLATES_DIR}", file=sys.stderr)
        return 1

    target_root = target.resolve()
    spec_dir = target_root / "spec"
    for folder in ("specs", "changes", "archive"):
        (spec_dir / folder).mkdir(parents=True, exist_ok=True)

    print(f"Inicializando R-SDD en: {target_root} (perfil: {profile})")
    _copy_if_needed(TEMPLATES_DIR / "constitution.md", spec_dir / "CONSTITUTION.md", force, "spec/CONSTITUTION.md")
    _copy_if_needed(TEMPLATES_DIR / "project.md", spec_dir / "PROJECT.md", force, "spec/PROJECT.md")
    _copy_if_needed(TEMPLATES_DIR / "state.md", spec_dir / "STATE.md", force, "spec/STATE.md")
    _copy_if_needed(TEMPLATES_DIR / "glossary.md", spec_dir / "GLOSSARY.md", force, "spec/GLOSSARY.md")
    _copy_if_needed(TEMPLATES_DIR / "agents.md", target_root / "AGENTS.md", force, "AGENTS.md")

    _write_if_needed(
        spec_dir / "specs" / "README.md",
        "# Specs vivas\n\nCrea una carpeta por dominio: `spec/specs/<dominio>/spec.md`.\n",
        force,
        "spec/specs/README.md",
    )
    _write_if_needed(
        spec_dir / "changes" / "README.md",
        "# Cambios en curso\n\nCada cambio vive en `spec/changes/<NNN-slug>/`.\n",
        force,
        "spec/changes/README.md",
    )
    _write_if_needed(
        spec_dir / "archive" / "README.md",
        "# Archivo\n\nSolo lectura. Cambios cerrados (`MERGED`) o abandonados (`ABANDONED`).\n",
        force,
        "spec/archive/README.md",
    )

    if profile != "minimal":
        (spec_dir / "decisions").mkdir(parents=True, exist_ok=True)
        (spec_dir / "architecture").mkdir(parents=True, exist_ok=True)
        (target_root / "contracts").mkdir(parents=True, exist_ok=True)
        _write_if_needed(
            spec_dir / "architecture" / "README.md",
            "# Arquitectura\n\nVisión, dominios, puertos y contratos (Nivel 2–3).\n",
            force,
            "spec/architecture/README.md",
        )
        _write_if_needed(
            target_root / "contracts" / "README.md",
            "# Contratos públicos compartidos\n\nAPIs, eventos y esquemas entre servicios.\n",
            force,
            "contracts/README.md",
        )

    if profile == "full":
        (spec_dir / "product").mkdir(parents=True, exist_ok=True)
        _copy_if_needed(TEMPLATES_DIR / "roadmap.md", spec_dir / "ROADMAP.md", force, "spec/ROADMAP.md")
        _write_if_needed(
            spec_dir / "product" / "README.md",
            "# Producto\n\nSolo Nivel 3: brief, PRD y épicas.\n",
            force,
            "spec/product/README.md",
        )

    if packs and "delivery" in packs:
        if not DELIVERY_TEMPLATES_DIR.is_dir():
            print(f"ERROR: no existe {DELIVERY_TEMPLATES_DIR}", file=sys.stderr)
            return 1
        _copy_if_needed(DELIVERY_TEMPLATES_DIR / "brief.md", spec_dir / "product" / "brief.md", force, "spec/product/brief.md")
        _copy_if_needed(DELIVERY_TEMPLATES_DIR / "prd.md", spec_dir / "product" / "prd.md", force, "spec/product/prd.md")
        _copy_if_needed(DELIVERY_TEMPLATES_DIR / "architecture.md", spec_dir / "architecture" / "vision.md", force, "spec/architecture/vision.md")
        _write_if_needed(
            spec_dir / "product" / "epics" / "README.md",
            "# Épicas\n\nDescomposición de épicas en cambios Nivel 1–2 usando `packs/delivery/templates/epic.md`.\n",
            force,
            "spec/product/epics/README.md",
        )

    if adapters:
        selected: list[str] = []
        valid_adapters = (*ADAPTER_SPECS, *SKILL_ADAPTER_TARGETS)
        for entry in adapters:
            if entry == "all":
                for k in valid_adapters:
                    if k not in selected:
                        selected.append(k)
            elif entry not in valid_adapters:
                print(f"ERROR: adaptador desconocido '{entry}'", file=sys.stderr)
                return 1
            elif entry not in selected:
                selected.append(entry)
        if any(name in ADAPTER_SPECS for name in selected) and not ADAPTERS_DIR.is_dir():
            print(f"ERROR: no existe {ADAPTERS_DIR}", file=sys.stderr)
            return 1
        if any(name in SKILL_ADAPTER_TARGETS for name in selected) and not SKILLS_DIR.is_dir():
            print(f"ERROR: no existe {SKILLS_DIR}", file=sys.stderr)
            return 1
        for name in selected:
            if name in ADAPTER_SPECS:
                rel_src, rel_dst = ADAPTER_SPECS[name]
                _copy_if_needed(ADAPTERS_DIR / rel_src, target_root / rel_dst, force, rel_dst)
            else:
                dst_root = SKILL_ADAPTER_TARGETS[name]
                for skill in SKILL_NAMES:
                    rel_dst = f"{dst_root}/{skill}/SKILL.md"
                    _copy_if_needed(SKILLS_DIR / skill / "SKILL.md", target_root / rel_dst, force, rel_dst)

    return 0


def next_change_number(spec_dir: Path) -> int:
    """Calcula el siguiente número NNN revisando changes/ y archive/."""
    highest = 0
    for folder_name in ("changes", "archive"):
        parent = spec_dir / folder_name
        if not parent.is_dir():
            continue
        for entry in parent.iterdir():
            if not entry.is_dir():
                continue
            match = CHANGE_NUM_PATTERN.match(entry.name)
            if match:
                highest = max(highest, int(match.group(1)))
    return highest + 1


def _git_short_head(cwd: Path) -> str | None:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0:
            sha = res.stdout.strip()
            return sha or None
    except OSError:
        return None
    return None


def _render_template(template_path: Path, replacements: dict[str, str]) -> str:
    content = template_path.read_text(encoding="utf-8")
    for old, new in replacements.items():
        content = content.replace(old, new)
    return content


def create_change(
    spec_dir: Path,
    slug: str,
    level: int = 2,
    domains: list[str] | None = None,
    *,
    parent: str | None = None,
) -> Path:
    """Crea una carpeta spec/changes/NNN-slug con las plantillas del nivel."""
    if not SLUG_PATTERN.match(slug):
        raise ValueError(f"Slug inválido '{slug}' (usa kebab-case: [a-z0-9-])")
    if level not in (1, 2, 3):
        raise ValueError(f"Nivel inválido '{level}' para carpeta de cambio (usa 1, 2 o 3)")

    num = next_change_number(spec_dir)
    prefix_match = CHANGE_NUM_PATTERN.match(slug)
    if prefix_match:
        prefix_num = int(prefix_match.group(1))
        stripped_slug = slug[prefix_match.end() :]
        if not stripped_slug or not SLUG_PATTERN.match(stripped_slug):
            raise ValueError(f"Slug inválido '{slug}' (usa kebab-case: [a-z0-9-])")
        if prefix_num == num:
            slug = stripped_slug
        else:
            raise ValueError(
                f"El slug '{slug}' incluye prefijo numérico '{prefix_num:03d}-' "
                f"que no coincide con el siguiente consecutivo '{num:03d}-'. "
                f"Pasa solo '{stripped_slug}' (la CLI autonumera automáticamente)."
            )
    change_id = f"{num:03d}-{slug}"
    change_dir = spec_dir / "changes" / change_id
    if change_dir.exists():
        raise FileExistsError(f"Ya existe el cambio {change_dir}")

    change_dir.mkdir(parents=True, exist_ok=False)
    today = date.today().isoformat()
    replacements = {
        "[ID: NNN-slug]": change_id,
        "[NNN-slug]": change_id,
        "`[NNN-slug]`": f"`{change_id}`",
        "[YYYY-MM-DD]": today,
    }

    for name in ("proposal.md", "tasks.md", "log.md"):
        rendered = _render_template(TEMPLATES_DIR / name, replacements)
        if name == "proposal.md" and parent and parent.strip():
            clean_parent = parent.strip()
            if "Padre (opcional):" in rendered:
                rendered = re.sub(
                    r"Padre \(opcional\):\s*[^\n]+",
                    f"Padre: {clean_parent}.",
                    rendered,
                    count=1,
                )
            else:
                rendered = rendered.replace("## 1. Por qué", f"Padre: {clean_parent}\n\n## 1. Por qué", 1)
        (change_dir / name).write_text(rendered, encoding="utf-8")

    if level >= 2:
        for name in ("design.md", "evidence.md"):
            rendered = _render_template(TEMPLATES_DIR / name, replacements)
            if name == "evidence.md":
                sha = _git_short_head(spec_dir.parent)
                if sha:
                    rendered = rendered.replace("[commit o referencia]", sha, 1)
            (change_dir / name).write_text(rendered, encoding="utf-8")

        dom_list = [d.strip() for d in (domains or ["dominio"]) if d.strip()]
        for dom in dom_list:
            dom_dir = change_dir / "specs" / dom
            dom_dir.mkdir(parents=True, exist_ok=True)
            delta_repl = {**replacements, "[dominio]": dom}
            rendered = _render_template(TEMPLATES_DIR / "delta-spec.md", delta_repl)
            (dom_dir / "spec.md").write_text(rendered, encoding="utf-8")

    return change_dir


def close_check(spec_dir: Path, change_id: str) -> rsdd_check.Report:
    """Comprueba si un cambio en spec/changes/<id> está listo para el Paso 9."""
    report = rsdd_check.Report()
    change_dir = spec_dir / "changes" / change_id
    if not change_dir.is_dir():
        report.error(f"No existe el cambio {change_dir}")
        return report

    proposal = change_dir / "proposal.md"
    if not proposal.is_file():
        report.error(f"{change_id}: falta proposal.md")
        return report

    prop_text = rsdd_check.read(proposal)
    status_match = rsdd_check.STATUS.search(prop_text)
    status = status_match.group(1) if status_match else None
    if status != "APPROVED":
        report.error(f"{change_id}/proposal.md: Estado debe ser APPROVED (actual: {status or 'ninguno'})")

    questions = rsdd_check.section(prop_text, "Preguntas abiertas")
    if questions and ("[Pendiente]" in questions or re.search(r"-\s*\[ \]", questions)):
        report.error(f"{change_id}/proposal.md: quedan preguntas abiertas")

    level_match = rsdd_check.LEVEL_ROW.search(prop_text)
    level = int(level_match.group(1)) if level_match else 0

    tasks = change_dir / "tasks.md"
    if not tasks.is_file():
        report.error(f"{change_id}: falta tasks.md")
    else:
        tasks_text = rsdd_check.read(tasks)
        rsdd_check.check_tasks(change_dir, report)
        pending_tasks = len(PENDING_TASK_PATTERN.findall(tasks_text))
        if pending_tasks > 0:
            report.error(f"{change_id}/tasks.md: quedan {pending_tasks} tarea(s) sin completar")

    log_file = change_dir / "log.md"
    if not log_file.is_file():
        report.error(f"{change_id}: falta log.md")
    else:
        log_text = rsdd_check.read(log_file)
        if any(ph in log_text for ph in ("[Tarea TXX]", "[Fecha]", "[Enlace a")):
            report.warn(f"{change_id}/log.md: contiene placeholders de plantilla sin completar")

    if level >= 2:
        if not (change_dir / "design.md").is_file():
            report.error(f"{change_id}: Nivel {level} sin design.md")
        deltas = change_dir / "specs"
        if not deltas.is_dir() or not any(deltas.glob("*/spec.md")):
            report.error(f"{change_id}: Nivel {level} sin deltas en specs/")
        evidence = change_dir / "evidence.md"
        if not evidence.is_file():
            report.error(f"{change_id}: Nivel {level} sin evidence.md")
        else:
            rsdd_check.validate_evidence_file(
                evidence, f"{change_id}/evidence.md", report, check_pending=True
            )
            ev_text = rsdd_check.read(evidence)
            if "Pendiente de " in ev_text or "[resultado o referencia]" in ev_text:
                report.error(f"{change_id}/evidence.md: contiene marcadores pendientes")

    changes_dir = spec_dir / "changes"
    if changes_dir.is_dir():
        active_children: list[str] = []
        for other in sorted(p for p in changes_dir.iterdir() if p.is_dir()):
            if other.name == change_id or other.name.startswith((".", "_")):
                continue
            other_prop = other / "proposal.md"
            if other_prop.is_file() and rsdd_check.parse_proposal_parent(rsdd_check.read(other_prop)) == change_id:
                active_children.append(other.name)
        if active_children:
            report.error(
                f"{change_id}: no se puede cerrar mientras existan cambios hijos activos ({', '.join(active_children)})"
            )

    return report


def format_status(spec_dir: Path) -> str:
    """Genera un resumen conciso de una pantalla sobre el estado de /spec."""
    lines: list[str] = [f"R-SDD status: {spec_dir}"]
    state = spec_dir / "STATE.md"
    if state.is_file():
        for raw in rsdd_check.read(state).splitlines():
            if raw.startswith("Última actualización:") or raw.startswith("Última sincronización de specs:"):
                lines.append(f"  {raw}")
    else:
        lines.append("  ERROR: falta STATE.md")

    specs_count = len(list((spec_dir / "specs").glob("*/spec.md"))) if (spec_dir / "specs").is_dir() else 0
    archive_count = (
        len([p for p in (spec_dir / "archive").iterdir() if p.is_dir() and not p.name.startswith(".")])
        if (spec_dir / "archive").is_dir()
        else 0
    )
    lines.append(f"  Specs vivas: {specs_count} | Archivados: {archive_count}")

    changes_dir = spec_dir / "changes"
    active = (
        sorted(p for p in changes_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
        if changes_dir.is_dir()
        else []
    )
    if not active:
        lines.append("  Cambios activos: ninguno")
    else:
        lines.append("  Cambios activos:")
        for ch in active:
            prop = ch / "proposal.md"
            status = "SIN_PROPUESTA"
            if prop.is_file():
                m = rsdd_check.STATUS.search(rsdd_check.read(prop))
                if m:
                    status = m.group(1)
            tasks_info = "0/0"
            tasks_file = ch / "tasks.md"
            if tasks_file.is_file():
                t_text = rsdd_check.read(tasks_file)
                total_t = len(rsdd_check.TASK_LINE.findall(t_text))
                done_t = len(re.findall(r"^\s*-\s*\[[xX]\]\s+T\d+\b", t_text, re.MULTILINE))
                tasks_info = f"{done_t}/{total_t}"
            lines.append(f"    - {ch.name} [{status}] tareas: {tasks_info}")

    return "\n".join(lines)


def _cmd_classify(args: argparse.Namespace) -> int:
    if args.interactive:
        a = int(input("A. Alcance (0=archivo, 1=dominio, 2=varios): ").strip())
        b = int(input("B. Reversibilidad (0=trivial, 1=esfuerzo, 2=irreversible): ").strip())
        c = int(input("C. Incertidumbre (0=claro, 1=cómo, 2=qué/quién): ").strip())
        d = int(input("D. Personas (0=una, 1=equipo, 2=varios equipos): ").strip())
        e = int(input("E. Exposición (0=interno, 1=usuarios, 2=seguridad/PII/pagos): ").strip())
    else:
        values = (args.a, args.b, args.c, args.d, args.e)
        if any(v is None for v in values):
            print("ERROR: indica --a --b --c --d --e o usa --interactive", file=sys.stderr)
            return 1
        a, b, c, d, e = values

    try:
        res = classify_risk(a, b, c, d, e)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print("| Eje | Puntuación (0/1/2) |")
    print("|---|---:|")
    print(f"| A. Alcance | {a} |")
    print(f"| B. Reversibilidad | {b} |")
    print(f"| C. Incertidumbre | {c} |")
    print(f"| D. Personas | {d} |")
    print(f"| E. Exposición | {e} |")
    override_txt = "Sí (B=2 o E=2)" if res["override"] else "No"
    print(f"| **Total y nivel** | **{res['total']} → Nivel {res['level']}** (Override: {override_txt}) |")
    print(f"Artefactos activados: {', '.join(res['artifacts'])}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rsdd", description="CLI ligera de R-SDD Toolkit.")
    parser.add_argument("--version", action="version", version=f"rsdd {get_version()}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Inicializa R-SDD en un proyecto")
    p_init.add_argument("--target", default=".", help="Directorio destino")
    p_init.add_argument("--profile", choices=["minimal", "standard", "full"], default="standard")
    p_init.add_argument("--pack", action="append", choices=["delivery"], help="Packs opcionales a copiar")
    p_init.add_argument(
        "--adapter",
        action="append",
        choices=["claude", "cursor", "copilot", "antigravity", "agents-skills", "claude-skills", "all"],
        help="Adaptadores ligeros de IDE/agente y Agent Skills estándar a instalar",
    )
    p_init.add_argument("--force", action="store_true", help="Sobrescribir archivos existentes")

    p_check = sub.add_parser("check", help="Ejecuta el validador determinista")
    p_check.add_argument("--spec-dir", default="spec")
    p_check.add_argument("--root", default=".")
    p_check.add_argument("--strict", action="store_true")
    p_check.add_argument("--check-links", action="store_true")

    p_cls = sub.add_parser("classify", help="Calcula clasificación A-E y nivel")
    p_cls.add_argument("--a", type=int, help="Alcance (0-2)")
    p_cls.add_argument("--b", type=int, help="Reversibilidad (0-2)")
    p_cls.add_argument("--c", type=int, help="Incertidumbre (0-2)")
    p_cls.add_argument("--d", type=int, help="Personas (0-2)")
    p_cls.add_argument("--e", type=int, help="Exposición (0-2)")
    p_cls.add_argument("--interactive", action="store_true", help="Modo entrevista interactiva")

    p_change = sub.add_parser("change", help="Gestiona cambios en spec/changes/")
    sub_change = p_change.add_subparsers(dest="change_cmd", required=True)

    p_new = sub_change.add_parser("new", help="Crea un cambio autonumerado NNN-slug")
    p_new.add_argument("slug", help="Nombre corto en kebab-case")
    p_new.add_argument("--level", type=int, choices=[1, 2, 3], default=2)
    p_new.add_argument("--domains", default="", help="Dominios separados por coma")
    p_new.add_argument("--parent", default="", help="ID opcional de cambio padre o épica (ej. 024-epic o EP-01)")
    p_new.add_argument("--spec-dir", default="spec")
    p_new.add_argument("--a", type=int)
    p_new.add_argument("--b", type=int)
    p_new.add_argument("--c", type=int)
    p_new.add_argument("--d", type=int)
    p_new.add_argument("--e", type=int)

    p_rc = sub_change.add_parser("ready-check", help="Verifica si un cambio está listo para Paso 7 (Implementar)")
    p_rc.add_argument("change_id", help="ID de la carpeta en spec/changes/")
    p_rc.add_argument("--spec-dir", default="spec")
    p_rc.add_argument("--root", default=".")
    p_rc.add_argument("--json", action="store_true", help="Salida en formato JSON")

    p_cc = sub_change.add_parser("close-check", help="Verifica si un cambio está listo para Paso 9")
    p_cc.add_argument("change_id", help="ID de la carpeta en spec/changes/")
    p_cc.add_argument("--spec-dir", default="spec")

    p_exp = sub_change.add_parser("export", help="Compila cambio a manifiesto JSON (change-manifest.v1)")
    p_exp.add_argument("change_id", help="ID del cambio")
    p_exp.add_argument("--spec-dir", default="spec")
    p_exp.add_argument("--out", default="", help="Ruta opcional de salida JSON")

    p_arch = sub_change.add_parser("archive", help="Fusiona deltas, archiva cambio y actualiza STATE.md")
    p_arch.add_argument("change_id", help="ID del cambio activo")
    p_arch.add_argument("--spec-dir", default="spec")
    p_arch.add_argument("--dry-run", action="store_true", help="Previsualiza sin modificar archivos")
    p_arch.add_argument("--skip-close-check", action="store_true", help="Omite close-check previo")

    p_ev = sub.add_parser("evidence", help="Gestiona expedientes evidence.md")
    sub_ev = p_ev.add_subparsers(dest="evidence_cmd", required=True)
    p_ev_build = sub_ev.add_parser("build", help="Genera evidence.md desde resultados JSON")
    p_ev_build.add_argument("change_id", help="ID del cambio activo")
    p_ev_build.add_argument("--results", required=True, help="Archivo JSON con resultados de ejecución")
    p_ev_build.add_argument("--spec-dir", default="spec")
    p_ev_build.add_argument("--json", action="store_true", help="Imprime resumen estructurado (Esquema C) por stdout")
    p_ev_build.add_argument("--json-out", help="Ruta opcional para guardar evidencia estructurada JSON")

    p_conf = sub.add_parser("conformance", help="Verifica conformidad Runtime-Compliant")
    p_conf.add_argument("--change", required=True, help="ID del cambio a verificar")
    p_conf.add_argument("--spec-dir", default="spec")
    p_conf.add_argument("--root", default=".")
    p_conf.add_argument(
        "--verify-diff-hash",
        action="store_true",
        help="Recomputa y verifica el sha256 del candidato congelado en evidence.md",
    )
    p_conf.add_argument("--json", action="store_true", help="Salida en formato JSON")

    p_status = sub.add_parser("status", help="Resumen rápido del estado de /spec")
    p_status.add_argument("--spec-dir", default="spec")

    p_state = sub.add_parser("state", help="Gestiona el índice spec/STATE.md")
    sub_state = p_state.add_subparsers(dest="state_cmd", required=True)
    p_state_sync = sub_state.add_parser("sync", help="Reconstruye ## 1. Cambios activos desde changes/ y archive/")
    p_state_sync.add_argument("--spec-dir", default="spec")
    p_state_sync.add_argument("--check", action="store_true", help="Comprueba sin escribir (exit 1 si está desfasado)")
    p_state_sync.add_argument("--json", action="store_true", help="Salida en formato JSON")

    p_metrics = sub.add_parser("metrics", help="Calcula métricas de verificación (VER-R07) en solo lectura")
    p_metrics.add_argument("--spec-dir", default="spec")
    p_metrics.add_argument("--max-wip", type=int, default=3, help="Límite máximo recomendado de cambios activos simultáneos (0 desactiva alerta)")
    p_metrics.add_argument("--json", action="store_true", help="Salida en formato JSON")
    p_metrics.add_argument("--out", default="", help="Ruta opcional para guardar el reporte")

    p_lint = sub.add_parser("lint", help="Audita calidad de specs y tests (VER-R12)")
    p_lint.add_argument("--spec-dir", default="spec")
    p_lint.add_argument("--root", default=".")
    p_lint.add_argument("--no-tests", action="store_true", help="Omite auditoría estática de tests")
    p_lint.add_argument("--strict", action="store_true", help="Falla ante cualquier hallazgo (por defecto solo HIGH)")
    p_lint.add_argument("--baseline", default="", help="Archivo JSON baseline (trinquete): falla solo por hallazgos nuevos")
    p_lint.add_argument("--update-baseline", default="", help="Crea o actualiza baseline JSON (se niega si subió deuda)")
    p_lint.add_argument("--json", action="store_true", help="Salida en formato JSON")

    p_detect = sub.add_parser("detect", help="Detecta stack, linters, CI y puertas Capa 1 sugeridas")
    p_detect.add_argument("--root", default=".", help="Raíz del repositorio a analizar")
    p_detect.add_argument("--json", action="store_true", help="Salida en formato JSON")

    p_review = sub.add_parser("review", help="Herramientas deterministas de Capa 3 (VER-R12)")
    sub_review = p_review.add_subparsers(dest="review_cmd", required=True)

    p_rev_pack = sub_review.add_parser("pack", help="Compila paquete de revisión de contexto limpio")
    p_rev_pack.add_argument("change_id", help="ID del cambio")
    p_rev_pack.add_argument("--spec-dir", default="spec")
    p_rev_pack.add_argument("--base", default="")
    p_rev_pack.add_argument("--head", default="HEAD")
    p_rev_pack.add_argument("--json", action="store_true")
    p_rev_pack.add_argument("--out", default="", help="Ruta opcional para guardar el paquete")

    p_rev_scope = sub_review.add_parser("check-scope", help="Verifica alcance del diff contra allowed_paths")
    p_rev_scope.add_argument("change_id", help="ID del cambio")
    p_rev_scope.add_argument("--spec-dir", default="spec")
    p_rev_scope.add_argument("--base", default="")
    p_rev_scope.add_argument("--head", default="HEAD")
    p_rev_scope.add_argument("--files", default="", help="Lista separada por comas de archivos a comprobar")
    p_rev_scope.add_argument(
        "--allow-spec-drift",
        action="store_true",
        help="Permite cambios en spec/specs/ o proposal/design/deltas (solo para cierre o reescalado aprobado)",
    )
    p_rev_scope.add_argument(
        "--strict-state",
        action="store_true",
        help="Trata spec/STATE.md como OUT-OF-SCOPE si no aparece en scope.allowed_paths (incluso sincronizado)",
    )
    p_rev_scope.add_argument(
        "--strict-proposal",
        action="store_true",
        help="Rechaza incluso transiciones puras de aprobación Paso 6 (Estado -> APPROVED y ## 8. Aprobación) en proposal.md",
    )
    p_rev_scope.add_argument("--json", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "init":
        return init_project(
            Path(args.target),
            args.profile,
            args.pack,
            args.force,
            adapters=args.adapter,
        )

    if args.command == "check":
        check_argv = ["--spec-dir", args.spec_dir, "--root", args.root]
        if args.strict:
            check_argv.append("--strict")
        if args.check_links:
            check_argv.append("--check-links")
        old_argv = sys.argv
        try:
            sys.argv = ["rsdd_check.py", *check_argv]
            return rsdd_check.main()
        finally:
            sys.argv = old_argv

    if args.command == "classify":
        return _cmd_classify(args)

    if args.command == "change":
        spec_dir = Path(args.spec_dir).resolve()
        if args.change_cmd == "new":
            level = args.level
            axes = (args.a, args.b, args.c, args.d, args.e)
            if all(v is not None for v in axes):
                level = int(classify_risk(*axes)["level"])
                if level == 0:
                    print("Nivel calculado: 0 (no requiere carpeta en spec/changes/).")
                    return 0
            domains = [d for d in args.domains.split(",") if d.strip()] if args.domains else None
            try:
                created = create_change(
                    spec_dir,
                    args.slug,
                    level=level,
                    domains=domains,
                    parent=args.parent or None,
                )
            except (ValueError, FileExistsError) as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            print(f"Cambio creado (Nivel {level}): {created}")
            return 0

        if args.change_cmd == "ready-check":
            rsdd_engine = _import_engine()

            report = rsdd_engine.ready_check(spec_dir, args.change_id, root=Path(args.root).resolve())
            ready = len(report.errors) == 0
            if args.json:
                print(
                    json.dumps(
                        {
                            "ready": ready,
                            "change_id": args.change_id,
                            "errors": report.errors,
                            "warnings": report.warnings,
                        },
                        ensure_ascii=False,
                        indent=2,
                    )
                )
            else:
                for msg in report.errors:
                    print(f"  ERROR  {msg}")
                for msg in report.warnings:
                    print(f"  WARN   {msg}")
                if not ready:
                    print(f"Resultado ready-check: {len(report.errors)} error(es)")
                else:
                    print(f"Resultado ready-check: {args.change_id} listo para Paso 7 (Implementar).")
            return 0 if ready else 1

        if args.change_cmd == "close-check":
            report = close_check(spec_dir, args.change_id)
            for msg in report.errors:
                print(f"  ERROR  {msg}")
            for msg in report.warnings:
                print(f"  WARN   {msg}")
            if report.errors:
                print(f"Resultado close-check: {len(report.errors)} error(es)")
                return 1
            print(f"Resultado close-check: {args.change_id} listo para Paso 9 (Unificar).")
            return 0

        if args.change_cmd in ("export", "archive"):
            rsdd_engine = _import_engine()

            if args.change_cmd == "export":
                try:
                    manifest = rsdd_engine.export_change_manifest(spec_dir, args.change_id)
                except (FileNotFoundError, ValueError) as exc:
                    print(f"ERROR: {exc}", file=sys.stderr)
                    return 1
                raw = json.dumps(manifest, ensure_ascii=False, indent=2)
                if args.out:
                    Path(args.out).write_text(raw + "\n", encoding="utf-8")
                    print(f"Manifiesto exportado en: {args.out}")
                else:
                    print(raw)
                return 0

            try:
                res = rsdd_engine.archive_change(
                    spec_dir,
                    args.change_id,
                    dry_run=args.dry_run,
                    skip_close_check=args.skip_close_check,
                )
            except (FileNotFoundError, FileExistsError, ValueError) as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 0

    if args.command == "evidence":
        rsdd_engine = _import_engine()

        spec_dir = Path(args.spec_dir).resolve()
        if args.evidence_cmd == "build":
            try:
                results = json.loads(Path(args.results).read_text(encoding="utf-8"))
                json_out = Path(args.json_out) if args.json_out else None
                ev_path, rescaled, summary = rsdd_engine.build_evidence_with_summary(
                    spec_dir, args.change_id, results, json_out=json_out
                )
            except (OSError, ValueError, json.JSONDecodeError) as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            if args.json:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            else:
                print(f"Evidencia generada: {ev_path}")
            if rescaled:
                print("AVISO: riesgo observado supera al declarado; reescalado obligatorio requerido.", file=sys.stderr)
                return 2
            return 0

    if args.command == "conformance":
        rsdd_engine = _import_engine()

        spec_dir = Path(args.spec_dir).resolve()
        root = Path(args.root).resolve()
        report = rsdd_engine.check_runtime_conformance(
            spec_dir,
            root,
            args.change,
            verify_diff_hash=args.verify_diff_hash,
        )
        compliant = len(report.errors) == 0
        if args.json:
            print(
                json.dumps(
                    {
                        "compliant": compliant,
                        "change": args.change,
                        "errors": report.errors,
                        "warnings": report.warnings,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
        else:
            for msg in report.errors:
                print(f"  ERROR  {msg}")
            for msg in report.warnings:
                print(f"  WARN   {msg}")
            print(f"Conformance ({args.change}): {'RUNTIME-COMPLIANT' if compliant else 'NON-COMPLIANT'}")
        return 0 if compliant else 1

    if args.command == "status":
        print(format_status(Path(args.spec_dir).resolve()))
        return 0

    if args.command == "state":
        rsdd_engine = _import_engine()

        spec_dir = Path(args.spec_dir).resolve()
        if args.state_cmd == "sync":
            try:
                res = rsdd_engine.sync_state(spec_dir, check_only=args.check)
            except FileNotFoundError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            if args.json:
                print(json.dumps(res, ensure_ascii=False, indent=2))
            elif args.check:
                if res["in_sync"]:
                    print("STATE.md sincronizado con spec/changes/ y spec/archive/.")
                else:
                    print("ERROR: STATE.md desfasado; ejecuta 'rsdd state sync'.", file=sys.stderr)
            else:
                print(
                    f"STATE.md sincronizado (activos: {len(res['active_changes'])}, archivados: {len(res['archived_changes'])})."
                )
            return 0 if (not args.check or res["in_sync"]) else 1

    if args.command == "metrics":
        rsdd_engine = _import_engine()

        spec_dir = Path(args.spec_dir).resolve()
        if not spec_dir.is_dir():
            print(f"ERROR: no existe {spec_dir}", file=sys.stderr)
            return 1
        metrics = rsdd_engine.compute_metrics(spec_dir, max_active_wip=args.max_wip)
        output_text = (
            json.dumps(metrics, ensure_ascii=False, indent=2)
            if args.json
            else rsdd_engine.format_metrics_markdown(metrics)
        )
        if args.out:
            out_path = Path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(output_text.rstrip() + "\n", encoding="utf-8")
            print(f"Reporte de métricas guardado en: {args.out}")
        else:
            print(output_text)
        return 0

    if args.command == "lint":
        rsdd_engine = _import_engine()

        res = rsdd_engine.lint_quality(
            Path(args.spec_dir).resolve(),
            Path(args.root).resolve(),
            check_tests=not args.no_tests,
        )
        if args.update_baseline:
            try:
                upd = rsdd_engine.update_lint_baseline(res, Path(args.update_baseline))
            except (OSError, ValueError, json.JSONDecodeError) as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            if args.json:
                print(json.dumps(upd, ensure_ascii=False, indent=2))
            else:
                print(f"Baseline actualizado ({upd['path']}): {upd['total']} hallazgo(s), {upd['resolved']} resuelto(s).")
            return 0

        if args.baseline:
            try:
                res = rsdd_engine.apply_lint_baseline(res, Path(args.baseline))
            except (FileNotFoundError, OSError, ValueError, json.JSONDecodeError) as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 2

        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(rsdd_engine.format_lint_markdown(res))
        summary = res["summary"]  # type: ignore[assignment]
        if args.strict:
            has_err = (summary["high"] + summary["medium"] + summary["low"]) > 0
        else:
            has_err = summary["high"] > 0
        return 1 if has_err else 0

    if args.command == "detect":
        rsdd_engine = _import_engine()

        info = rsdd_engine.detect_stack(Path(args.root).resolve())
        if args.json:
            print(json.dumps(info, ensure_ascii=False, indent=2))
        else:
            print(rsdd_engine.format_detect_markdown(info))
        return 0

    if args.command == "review":
        rsdd_engine = _import_engine()

        spec_dir = Path(args.spec_dir).resolve()
        if args.review_cmd == "check-scope":
            files_list = [f.strip() for f in args.files.split(",") if f.strip()] if args.files else None
            try:
                res = rsdd_engine.check_diff_scope(
                    spec_dir,
                    args.change_id,
                    base=args.base,
                    head=args.head,
                    files=files_list,
                    allow_spec_drift=args.allow_spec_drift,
                    allow_state_sync=not args.strict_state,
                    allow_approval_transition=not args.strict_proposal,
                )
            except FileNotFoundError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            if args.json:
                print(json.dumps(res, ensure_ascii=False, indent=2))
            else:
                if res["compliant"]:
                    print(f"Scope OK ({args.change_id}): {len(res['checked_files'])} archivo(s) verificados.")
                else:
                    for v in res["violations"]:  # type: ignore[attr-defined]
                        code = v.get("code", "SCOPE-VIOLATION")
                        print(f"  ERROR  [{code}] {v['file']}: {v['reason']}")
            return 0 if res["compliant"] else 1

        if args.review_cmd == "pack":
            try:
                pack = rsdd_engine.build_review_pack(
                    spec_dir, args.change_id, base=args.base, head=args.head
                )
            except FileNotFoundError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
            out_txt = (
                json.dumps(pack, ensure_ascii=False, indent=2)
                if args.json
                else rsdd_engine.format_review_pack_markdown(pack)
            )
            if args.out:
                out_p = Path(args.out)
                out_p.parent.mkdir(parents=True, exist_ok=True)
                out_p.write_text(out_txt.rstrip() + "\n", encoding="utf-8")
                print(f"Paquete de revisión guardado en: {args.out}")
            else:
                print(out_txt)
            return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
