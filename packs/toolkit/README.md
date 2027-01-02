# Pack R-SDD Toolkit (opcional)

Pack opcional orientado a reducir la fricción al redactar y verificar
artefactos R-SDD sin acoplar `Core` a ninguna herramienta.

- **Dependencia**: requiere únicamente `R-SDD Core` (`>= 0.3.0`).
- **Degradación limpia**: si dejas de usar `Toolkit`, todos los archivos de
  `/spec` siguen siendo Markdown puro 100% editables a mano.

## 1. Flujos conversacionales (`prompts/`)

Flujos agnósticos para cualquier agente o IDE de IA, pensados para sustituir el
síndrome de la página en blanco por entrevistas fluidas paso a paso:

| Flujo | Cuándo usarlo | Qué genera o completa |
|---|---|---|
| [`prompts/entrevista-proyecto.md`](prompts/entrevista-proyecto.md) | Al arrancar un proyecto nuevo o brownfield | `spec/PROJECT.md`, `spec/CONSTITUTION.md` y `spec/STATE.md` |
| [`prompts/entrevista-cambio.md`](prompts/entrevista-cambio.md) | Al iniciar cualquier petición o cambio | Clasificación A–E, `proposal.md`, `design.md`, deltas y `tasks.md` |
| [`prompts/asistente-cierre.md`](prompts/asistente-cierre.md) | En Pasos 8 y 9 antes de archivar | `evidence.md`, riesgo observado, fusión y `STATE.md` |
| [`prompts/entrevista-delivery.md`](prompts/entrevista-delivery.md) | Solo en Nivel 3 si usas `packs/delivery/` | `brief.md`, `prd.md`, `vision.md` y troceado en cambios Nivel 1–2 |

## 2. CLI ligera (`cli/rsdd.py`)

Implementada en biblioteca estándar de Python 3 (cero dependencias externas).
Delega la validación en `scripts/rsdd_check.py`. Puede ejecutarse directamente o
instalarse sin dependencias con `pip install .` / `pipx install .` (`rsdd --version`).

| Comando | Propósito |
|---|---|
| `rsdd --version` | Muestra la versión vigente de R-SDD |
| `python packs/toolkit/cli/rsdd.py init [--target .] [--profile standard] [--pack delivery] [--adapter all]` | Inicializa `/spec`, `AGENTS.md`, packs y adaptadores ligeros de IDE/agente |
| `python packs/toolkit/cli/rsdd.py check [--strict] [--check-links]` | Ejecuta el validador determinista `rsdd_check.py` |
| `python packs/toolkit/cli/rsdd.py classify --a 1 --b 2 --c 0 --d 0 --e 0` | Calcula suma, nivel, override `B=2`/`E=2` y tabla Markdown (soporta `--interactive`) |
| `python packs/toolkit/cli/rsdd.py change new <slug> [--level 2] [--domains auth,pagos] [--parent NNN-slug]` | Crea `spec/changes/NNN-slug/` autonumerado con plantillas del nivel y padre opcional |
| `python packs/toolkit/cli/rsdd.py change ready-check <NNN-slug> [--json]` | Verifica completitud, deltas cubiertos y cero hallazgos `HIGH` antes del Paso 7 |
| `python packs/toolkit/cli/rsdd.py change close-check <NNN-slug>` | Comprueba si propuesta, tareas y `evidence.md` están listos para Paso 9 |
| `python packs/toolkit/cli/rsdd.py change export <NNN-slug>` | Compila `/spec` + cambio a JSON conforme a [`contracts/change-manifest.v1.md`](../../contracts/change-manifest.v1.md) |
| `python packs/toolkit/cli/rsdd.py change archive <NNN-slug> [--dry-run]` | Fusiona deltas en specs vivas, archiva el cambio y actualiza `STATE.md` |
| `python packs/toolkit/cli/rsdd.py evidence build <NNN-slug> --results r.json [--json] [--json-out ev.json]` | Genera `evidence.md` (con `sha256` del diff) desde resultados reales, actualiza `tasks.md` opcionalmente y emite Esquema C |
| `python packs/toolkit/cli/rsdd.py conformance --change <NNN-slug> [--verify-diff-hash]` | Certifica conformidad `Runtime-Compliant` del cambio (opcionalmente verifica `sha256` del diff) |
| `python packs/toolkit/cli/rsdd.py status` | Muestra un resumen rápido de `STATE.md`, specs vivas y cambios activos |
| `python packs/toolkit/cli/rsdd.py detect [--root .] [--json]` | Detecta stacks, gestores, linters, CI y puertas Capa 1 sugeridas en solo lectura |
| `python packs/toolkit/cli/rsdd.py state sync [--check] [--json]` | Reconstruye `## 1. Cambios activos` en `STATE.md` desde `changes/` y `archive/` |
| `python packs/toolkit/cli/rsdd.py metrics [--max-wip 3] [--json] [--out reporte.md]` | Calcula métricas de verificación (`VER-R07`) y alerta si se supera el límite WIP en solo lectura |
| `python packs/toolkit/cli/rsdd.py lint [--baseline <ruta> | --update-baseline <ruta>] [--strict] [--json]` | Audita ambigüedad en specs, verde falso en tests y fugas de secretos (`INV-04`, `VER-R12`) |
| `python packs/toolkit/cli/rsdd.py review check-scope <NNN-slug> [--allow-spec-drift] [--strict-state] [--strict-proposal]` | Verifica archivos del diff frente a `scope`, solo lectura en `archive/` y deriva de spec (`SPEC-DRIFT-DURING-BUILD`), tolerando `STATE.md` sincronizado y transiciones puras de aprobación Paso 6 |
| `python packs/toolkit/cli/rsdd.py review pack <NNN-slug> [--out pack.md]` | Compila paquete adversarial de contexto limpio para Capa 3 (6 preguntas, seguridad acotada si `E >= 1` e *Implementation Repair Brief*) |

Tests unitarios del CLI:

```bash
python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v
```

## 3. Adaptadores ligeros y *Agent Skills* (`adapters/` y `skills/`)

Plantillas mínimas para Claude Code, Cursor, GitHub Copilot y Antigravity
([`adapters/README.md`](adapters/README.md)), y 5 *Agent Skills* estándar
(`agentskills.io`: `rsdd-bootstrap`, `rsdd-propose`, `rsdd-implement`,
`rsdd-review`, `rsdd-close`) instalables en `.agents/skills/` y `.claude/skills/`
sin duplicar `/spec` (`AGT-R08`, [`skills/README.md`](skills/README.md)).

## 4. GitHub Composite Action (`action/`)

Acción reutilizable sin Node.js ni Docker para ejecutar `rsdd_check.py` en CI.
Documentación y ejemplos en [`action/README.md`](action/README.md).
