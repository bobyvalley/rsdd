<!-- R-SDD — Cambio 017 — Nivel 2 -->

# PROPOSAL — 017-agent-skills-y-repair-brief

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-11-30
Aprobado por: Roberto Lavalle (2026-11-30)

## 1. Por qué

Para reducir la fricción diaria de uso con agentes de IA y hacer más accionable la Capa 3 sin acoplar `Core`:

1. **Agent Skills estándar (`agentskills.io`)**: empaquetar los flujos clave de R-SDD (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`) en `packs/toolkit/skills/` instalables en `.agents/skills/` y `.claude/skills/` vía `rsdd init --adapter`.
2. **Implementation Repair Brief + seguridad acotada al diff (`E >= 1`)**: cuando el revisor independiente emite `revise` o `block`, necesita un formato autocontenido que el implementador pueda ejecutar en una sesión limpia sin arrastrar el chat de revisión, más un checklist corto de seguridad cuando hay exposición (`E >= 1`).
3. **Ergonomía de prompts**: reforzar la entrevista de una pregunta por turno con opción recomendada, la regla de corte verificable en una sesión y la distinción entre autoverificación y aceptación independiente.

## 2. Qué cambia

- `packs/toolkit/skills/`: 4 skills estándar (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`) + `README.md`.
- `packs/toolkit/cli/rsdd.py` y `pyproject.toml`: soporte `--adapter agents-skills` (`.agents/skills/`), `--adapter claude-skills` (`.claude/skills/`), inclusión en `--adapter all` y `data-files` para PyPI.
- `packs/toolkit/cli/rsdd_engine.py`: `SCOPED_SECURITY_CHECKLIST` (`E >= 1`) y `REPAIR_BRIEF_TEMPLATE` en `build_review_pack` / `format_review_pack_markdown` (`review_pack_version: "1.1"`).
- Tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `test_rsdd_cli.py`.
- Prompts, docs y release `1.7.0`.

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca `packs/toolkit/`, `docs/`, `spec/`, `pyproject.toml` y `README*.md` |
| B. Reversibilidad | 1 | Cambios aditivos y 100% retrocompatibles con `1.x` |
| C. Incertidumbre | 1 | Integración limpia de `data-files` y formato `review pack` |
| D. Personas | 1 | Afecta a usuarios de `rsdd init` y `rsdd review pack` |
| E. Exposición | 1 | Incluye checklist de seguridad acotada al diff |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `agentes`, `verificacion`.
- Rutas permitidas (opcional): `packs/toolkit/`, `docs/`, `spec/`, `pyproject.toml`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`, `contracts/change-manifest.v1.md`.

## 5. Criterios de aceptación

- [AC-01] Given `packs/toolkit/skills/`, When se inspecciona, Then existen las 4 skills estándar (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`) con frontmatter YAML (`name`, `description`) y `packs/toolkit/skills/README.md`.
- [AC-02] Given `rsdd init --adapter agents-skills --adapter claude-skills` y `--adapter all`, When se ejecuta sobre un directorio destino, Then instala las 4 skills en `.agents/skills/` y `.claude/skills/` sin sobrescribir archivos existentes sin `--force`.
- [AC-03] Given `rsdd review pack <id>`, When `E >= 1`, Then incluye `"exposure"`, `"security_checklist"` (5 ítems) y `"repair_brief_template"` en JSON y Markdown; y cuando `E == 0`, omite la checklist de seguridad (`[]` / `No aplica`).
- [AC-04] Given `pyproject.toml`, los prompts (`entrevista-cambio.md`, `asistente-cierre.md`) y la documentación ES/EN, When se revisan, Then empaquetan las 4 skills y documentan la `v1.7.0`.
- [AC-05] Given el repositorio en `1.7.0`, When se ejecutan `rsdd_check.py --strict --check-links`, `examples/minimal`, `examples/todo-api`, `state sync --check`, `lint`, `conformance`, las 5 suites `unittest` e `init-rsdd.ps1`, Then todos pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Sustituir `STATE.md` o `tasks.md` por `feature_list.json` o `PROGRESS.md`.
- Añadir `init.sh` bash-only o eliminar la fusión de deltas del Paso 9.

## 7. Preguntas abiertas

Ninguna.
