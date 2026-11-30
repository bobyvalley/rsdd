<!-- R-SDD — Cambio 019 — Nivel 2 -->

# PROPOSAL — 019-skill-implement-y-flujo-sin-codigo

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-11-30
Aprobado por: Roberto Lavalle (2026-11-30)

## 1. Por qué

Con las 4 *Agent Skills* actuales (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`), el humano aún tiene que redactar manualmente las instrucciones del Paso 7 (implementación y reparación tras un `revise`). Incorporar `rsdd-implement` cierra el ciclo completo en 5 skills estándar y documenta el modo de desarrollo 100% delegado en agentes sin código manual por el humano.

## 2. Qué cambia

- `packs/toolkit/skills/rsdd-implement/SKILL.md`: 5.ª *Agent Skill* estándar para el Paso 7 y ejecución de *Implementation Repair Briefs*.
- `packs/toolkit/cli/rsdd.py` y `pyproject.toml`: registro de `rsdd-implement` en `SKILL_NAMES` y `[tool.setuptools.data-files]`.
- `packs/toolkit/cli/test_rsdd_cli.py`: verificación de las 5 skills en `test_init_with_agent_skills_adapters_and_no_overwrite`.
- `docs/07-escenarios.md`, `packs/toolkit/skills/README.md`, `packs/toolkit/adapters/README.md`, `packs/toolkit/README.md`, `docs/en/06-concurrency-metrics-and-ide-adapters.md` y release `1.9.0`.

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca `packs/toolkit/`, `docs/`, `spec/`, `pyproject.toml` y `README*.md` |
| B. Reversibilidad | 1 | Skill aditiva y 100% retrocompatible con `1.x` |
| C. Incertidumbre | 1 | Alineación de guardarraíles entre `rsdd-implement` y `rsdd-review` |
| D. Personas | 1 | Afecta a adoptantes que operan R-SDD con agentes |
| E. Exposición | 1 | Refuerza límites `INV-05` y `SPEC-DRIFT-DURING-BUILD` |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `agentes`.
- Rutas permitidas (opcional): `packs/toolkit/`, `docs/`, `spec/`, `pyproject.toml`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`, `contracts/change-manifest.v1.md`.

## 5. Criterios de aceptación

- [AC-01] Given `packs/toolkit/skills/rsdd-implement/SKILL.md`, When se inspecciona, Then incluye frontmatter YAML (`name: rsdd-implement`, `description`), flujo de Paso 7 y modo *Implementation Repair Brief*, validación con `check-scope`/`lint` y prohibición de autoaprobación (`INV-05`).
- [AC-02] Given `rsdd init --adapter agents-skills`, `--adapter claude-skills` y `--adapter all`, When se ejecuta, Then instala las 5 skills (incluida `rsdd-implement`) sin sobrescribir sin `--force`, y `pyproject.toml` la empaqueta en `data-files`.
- [AC-03] Given `docs/07-escenarios.md` (`### 2.4`), `packs/toolkit/skills/README.md`, `packs/toolkit/adapters/README.md`, `packs/toolkit/README.md` y `docs/en/06-concurrency-metrics-and-ide-adapters.md`, When se revisan, Then documentan el flujo completo en 5 skills sin código manual y sus límites honestos.
- [AC-04] Given el repositorio en `1.9.0`, When se ejecutan todas las puertas deterministas y las 5 suites `unittest`, Then pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Acoplar `Core` a un runtime o proveedor concreto (`AGT-NF02`).

## 7. Preguntas abiertas

Ninguna.
