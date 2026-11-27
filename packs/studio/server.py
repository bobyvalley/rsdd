#!/usr/bin/env python3
"""Servidor local opcional (local-first) de R-SDD Studio.

Solo biblioteca estándar de Python 3. Lee y escribe directamente archivos
Markdown en /spec sin base de datos propia, escuchando por defecto en 127.0.0.1
y bloqueando escrituras sobre spec/archive/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

STUDIO_DIR = Path(__file__).resolve().parent
STATIC_DIR = STUDIO_DIR / "static"
REPO_ROOT = STUDIO_DIR.parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
CLI_DIR = REPO_ROOT / "packs" / "toolkit" / "cli"

for extra in (SCRIPTS_DIR, CLI_DIR):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

import rsdd  # noqa: E402
import rsdd_check  # noqa: E402

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
}


def safe_resolve(base_dir: Path, rel_path: str) -> Path:
    """Resuelve rel_path dentro de base_dir; lanza PermissionError si escapa."""
    if not rel_path or Path(rel_path).is_absolute():
        raise PermissionError("Ruta absoluta o vacía no permitida")
    base_resolved = base_dir.resolve()
    candidate = (base_resolved / rel_path).resolve()
    try:
        candidate.relative_to(base_resolved)
    except ValueError as exc:
        raise PermissionError(f"Acceso fuera de {base_resolved} denegado") from exc
    if candidate == base_resolved:
        raise PermissionError("No se permite operar directamente sobre la raíz")
    return candidate


def is_in_archive(spec_dir: Path, resolved: Path) -> bool:
    """Devuelve True si resolved pertenece a spec_dir/archive/."""
    archive_dir = (spec_dir / "archive").resolve()
    try:
        resolved.relative_to(archive_dir)
        return True
    except ValueError:
        return False


def _collect_status(spec_dir: Path, root: Path) -> dict[str, object]:
    report = rsdd_check.Report()
    rsdd_check.check_base(spec_dir, root, report)
    rsdd_check.check_living_specs(spec_dir, report)
    rsdd_check.check_changes(spec_dir, report)
    rsdd_check.check_archive(spec_dir, report)

    state_summary: dict[str, str] = {}
    state_file = spec_dir / "STATE.md"
    if state_file.is_file():
        for line in rsdd_check.read(state_file).splitlines():
            if line.startswith("Última actualización:"):
                state_summary["updated_at"] = line.split(":", 1)[1].strip()
            elif line.startswith("Última sincronización de specs:"):
                state_summary["synced_at"] = line.split(":", 1)[1].strip()
            elif line.startswith("Fase actual"):
                state_summary["phase"] = line.split(":", 1)[1].strip()

    specs = (
        sorted(p.parent.name for p in (spec_dir / "specs").glob("*/spec.md"))
        if (spec_dir / "specs").is_dir()
        else []
    )
    changes = []
    changes_dir = spec_dir / "changes"
    if changes_dir.is_dir():
        for ch in sorted(p for p in changes_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
            status = "SIN_PROPUESTA"
            prop = ch / "proposal.md"
            if prop.is_file():
                m = rsdd_check.STATUS.search(rsdd_check.read(prop))
                if m:
                    status = m.group(1)
            changes.append({"id": ch.name, "status": status})

    archive = (
        sorted(p.name for p in (spec_dir / "archive").iterdir() if p.is_dir() and not p.name.startswith("."))
        if (spec_dir / "archive").is_dir()
        else []
    )

    return {
        "spec_dir": str(spec_dir),
        "errors": report.errors,
        "warnings": report.warnings,
        "specs": specs,
        "changes": changes,
        "archive": archive,
        "state_summary": state_summary,
    }


def _collect_files(spec_dir: Path) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {
        "base": [],
        "specs": [],
        "changes": [],
        "decisions": [],
        "archive": [],
    }
    if not spec_dir.is_dir():
        return groups

    for p in sorted(spec_dir.rglob("*.md")):
        rel = p.relative_to(spec_dir).as_posix()
        top = rel.split("/", 1)[0]
        if "/" not in rel:
            groups["base"].append(rel)
        elif top in groups:
            groups[top].append(rel)
        else:
            groups["base"].append(rel)
    return groups


def _render_proposal_from_payload(
    change_id: str,
    level: int,
    override: bool,
    total: int,
    payload: dict[str, object],
) -> str:
    today = date.today().isoformat()
    title = str(payload.get("title") or change_id).strip()
    why = str(payload.get("why") or "[Contexto pendiente]").strip()
    what_items = payload.get("what") or ["[Cambio concreto]"]
    if isinstance(what_items, str):
        what_lines = [line.strip("- ").strip() for line in what_items.splitlines() if line.strip()]
    else:
        what_lines = [str(item).strip() for item in what_items if str(item).strip()]
    if not what_lines:
        what_lines = ["[Cambio concreto]"]

    domains = payload.get("domains") or ["dominio"]
    if isinstance(domains, str):
        dom_list = [d.strip() for d in domains.split(",") if d.strip()]
    else:
        dom_list = [str(d).strip() for d in domains if str(d).strip()]
    dom_refs = ", ".join(f"`/spec/specs/{d}`" for d in dom_list) or "`/spec/specs/dominio`"

    a, b, c, d, e = (int(payload.get(k, 0)) for k in ("a", "b", "c", "d", "e"))
    override_txt = "Sí" if override else "No"

    scenarios = payload.get("scenarios") or []
    scen_lines: list[str] = []
    if isinstance(scenarios, list) and scenarios:
        for sc in scenarios:
            if not isinstance(sc, dict):
                continue
            req = str(sc.get("req") or "DOM-R01").strip()
            name = str(sc.get("name") or "escenario principal").strip()
            given = str(sc.get("given") or "...").strip()
            when = str(sc.get("when") or "...").strip()
            then = str(sc.get("then") or "...").strip()
            scen_lines.extend(
                [
                    f"- [{req}] Escenario: {name}",
                    f"  - Given {given}",
                    f"  - When {when}",
                    f"  - Then {then}",
                ]
            )
    if not scen_lines:
        scen_lines = [
            "- [DOM-R01] Escenario: principal",
            "  - Given [...]",
            "  - When [...]",
            "  - Then [...]",
        ]

    out_of_scope = str(payload.get("out_of_scope") or "[Qué queda explícitamente fuera]").strip()
    questions = payload.get("questions") or []
    q_lines: list[str] = []
    if isinstance(questions, str):
        q_items = [q.strip() for q in questions.splitlines() if q.strip()]
    else:
        q_items = [str(q).strip() for q in questions if str(q).strip()]
    for idx, q in enumerate(q_items, start=1):
        q_lines.append(f"- [ ] [Q{idx:02d}] {q}")
    status = "CLARIFYING" if q_lines else "DRAFT"
    if not q_lines:
        q_lines = ["Ninguna."]

    what_md = "\n".join(f"- {item}" for item in what_lines)
    scen_md = "\n".join(scen_lines)
    q_md = "\n".join(q_lines)

    return (
        f"# PROPOSAL — {change_id} {title}\n\n"
        f"Autor: R-SDD Studio | Fecha: {today} | Estado: {status}\n\n"
        f"## 1. Por qué (problema u oportunidad)\n\n{why}\n\n"
        f"## 2. Qué cambia\n\n{what_md}\n\n"
        "## 3. Clasificación de nivel (ejes A–E)\n\n"
        "| Eje | Puntuación (0/1/2) | Justificación breve |\n"
        "|---|---|---|\n"
        f"| A. Alcance | {a} | Definido en asistente |\n"
        f"| B. Reversibilidad | {b} | Definido en asistente |\n"
        f"| C. Incertidumbre | {c} | Definido en asistente |\n"
        f"| D. Personas | {d} | Definido en asistente |\n"
        f"| E. Exposición | {e} | Definido en asistente |\n"
        f"| **Total y nivel** | **{total} → Nivel {level}** | Override aplicado (B=2 o E=2): {override_txt} |\n\n"
        "## 4. Impacto y riesgo\n\n"
        f"- Dominios afectados: [{dom_refs}].\n"
        "- Contratos públicos afectados: [Ninguno | Lista].\n\n"
        "## 5. Criterios de aceptación (Given/When/Then) y RNF\n\n"
        f"{scen_md}\n\n"
        "## 6. Fuera de alcance de este cambio\n\n"
        f"- {out_of_scope}\n\n"
        "## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)\n\n"
        f"{q_md}\n\n"
        "## 8. Aprobación\n\n"
        "- Aprobado por: [Pendiente] | Fecha: [YYYY-MM-DD] | Nivel: "
        f"{level}.\n"
    )


def create_server(
    spec_dir: Path,
    root: Path,
    host: str = "127.0.0.1",
    port: int = 8765,
) -> ThreadingHTTPServer:
    """Crea una instancia ThreadingHTTPServer configurada para spec_dir."""
    spec_resolved = spec_dir.resolve()
    root_resolved = root.resolve()

    class StudioHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            return

        def _send_json(self, status: int, data: object) -> None:
            body = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", CONTENT_TYPES[".json"])
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _send_bytes(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _read_json(self) -> dict[str, object]:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            parsed = json.loads(raw.decode("utf-8"))
            if not isinstance(parsed, dict):
                raise ValueError("El cuerpo JSON debe ser un objeto")
            return parsed

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/" or path == "/index.html":
                target = STATIC_DIR / "index.html"
                self._send_bytes(HTTPStatus.OK, target.read_bytes(), CONTENT_TYPES[".html"])
                return

            if path.startswith("/static/"):
                rel = path[len("/static/") :]
                try:
                    target = safe_resolve(STATIC_DIR, rel)
                except PermissionError:
                    self._send_json(HTTPStatus.FORBIDDEN, {"error": "Acceso denegado"})
                    return
                if not target.is_file():
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "No encontrado"})
                    return
                ctype = CONTENT_TYPES.get(target.suffix, "application/octet-stream")
                self._send_bytes(HTTPStatus.OK, target.read_bytes(), ctype)
                return

            if path == "/api/status":
                self._send_json(HTTPStatus.OK, _collect_status(spec_resolved, root_resolved))
                return

            if path == "/api/files":
                self._send_json(HTTPStatus.OK, _collect_files(spec_resolved))
                return

            if path == "/api/file":
                params = parse_qs(parsed.query)
                rel = params.get("path", [""])[0]
                try:
                    target = safe_resolve(spec_resolved, rel)
                except PermissionError as exc:
                    self._send_json(HTTPStatus.FORBIDDEN, {"error": str(exc)})
                    return
                if not target.is_file():
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Archivo no encontrado"})
                    return
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "path": target.relative_to(spec_resolved).as_posix(),
                        "content": target.read_text(encoding="utf-8"),
                        "readonly": is_in_archive(spec_resolved, target),
                    },
                )
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada"})

        def do_PUT(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path != "/api/file":
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada"})
                return

            try:
                payload = self._read_json()
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                return

            rel = str(payload.get("path") or "")
            content = payload.get("content")
            if not isinstance(content, str):
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "'content' debe ser texto"})
                return

            try:
                target = safe_resolve(spec_resolved, rel)
            except PermissionError as exc:
                self._send_json(HTTPStatus.FORBIDDEN, {"error": str(exc)})
                return

            if is_in_archive(spec_resolved, target):
                self._send_json(
                    HTTPStatus.FORBIDDEN,
                    {"error": "spec/archive/ es solo lectura (ART-R06)"},
                )
                return

            if target.suffix.lower() != ".md":
                self._send_json(
                    HTTPStatus.FORBIDDEN,
                    {"error": "Solo se permite escribir archivos .md"},
                )
                return

            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            self._send_json(
                HTTPStatus.OK,
                {"saved": target.relative_to(spec_resolved).as_posix()},
            )

        def do_POST(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            try:
                payload = self._read_json()
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                return

            if parsed.path == "/api/classify":
                try:
                    res = rsdd.classify_risk(
                        int(payload["a"]),
                        int(payload["b"]),
                        int(payload["c"]),
                        int(payload["d"]),
                        int(payload["e"]),
                    )
                except (KeyError, TypeError, ValueError) as exc:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                    return
                self._send_json(HTTPStatus.OK, res)
                return

            if parsed.path == "/api/changes":
                slug = str(payload.get("slug") or "").strip()
                try:
                    res = rsdd.classify_risk(
                        int(payload.get("a", 0)),
                        int(payload.get("b", 0)),
                        int(payload.get("c", 0)),
                        int(payload.get("d", 0)),
                        int(payload.get("e", 0)),
                    )
                except (TypeError, ValueError) as exc:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                    return

                level = int(res["level"])
                if level == 0:
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "change_id": None,
                            "level": 0,
                            "message": "Nivel 0 (Directo): no requiere carpeta en spec/changes/.",
                        },
                    )
                    return

                raw_domains = payload.get("domains")
                if isinstance(raw_domains, str):
                    domains = [d.strip() for d in raw_domains.split(",") if d.strip()]
                elif isinstance(raw_domains, list):
                    domains = [str(d).strip() for d in raw_domains if str(d).strip()]
                else:
                    domains = None

                try:
                    change_dir = rsdd.create_change(
                        spec_resolved, slug, level=level, domains=domains
                    )
                except (ValueError, FileExistsError) as exc:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                    return

                proposal_text = _render_proposal_from_payload(
                    change_dir.name, level, bool(res["override"]), int(res["total"]), payload
                )
                (change_dir / "proposal.md").write_text(proposal_text, encoding="utf-8")
                files = sorted(
                    p.relative_to(spec_resolved).as_posix() for p in change_dir.rglob("*.md")
                )
                self._send_json(
                    HTTPStatus.CREATED,
                    {
                        "change_id": change_dir.name,
                        "level": level,
                        "path": change_dir.relative_to(spec_resolved).as_posix(),
                        "files": files,
                    },
                )
                return

            if parsed.path == "/api/close-check":
                change_id = str(payload.get("change_id") or "").strip()
                if not change_id or not re.match(r"^[a-zA-Z0-9._-]+$", change_id):
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "change_id inválido"})
                    return
                report = rsdd.close_check(spec_resolved, change_id)
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "ready": len(report.errors) == 0,
                        "errors": report.errors,
                        "warnings": report.warnings,
                    },
                )
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada"})

    return ThreadingHTTPServer((host, port), StudioHandler)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="R-SDD Studio (UI local opcional)")
    parser.add_argument("--spec-dir", default="spec", help="Directorio /spec a gestionar")
    parser.add_argument("--root", default=".", help="Raíz del repositorio")
    parser.add_argument("--host", default="127.0.0.1", help="Host de escucha (por defecto 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Puerto HTTP local")
    args = parser.parse_args(argv)

    spec_dir = Path(args.spec_dir).resolve()
    root = Path(args.root).resolve()
    if not spec_dir.is_dir():
        print(f"ERROR: no existe {spec_dir}", file=sys.stderr)
        return 1

    server = create_server(spec_dir, root, host=args.host, port=args.port)
    actual_port = server.server_address[1]
    print(f"R-SDD Studio activo en http://{args.host}:{actual_port} (spec: {spec_dir})")
    print("Pulsa Ctrl+C para detener.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nR-SDD Studio detenido.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
