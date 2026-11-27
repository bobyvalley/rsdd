# PROPOSAL — [009-cierre-atomico-y-bugs-motor] Cierre atómico y corrección de bugs del motor

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

La auditoría P0 de Fase 2 en **Speklay** detectó tres bugs reales en el motor
determinista (`packs/toolkit/cli/rsdd_engine.py`) y dos huecos operativos de
cierre para runtimes externos:

1. `REPO_ROOT = CLI_DIR.parents[1]` apuntaba a `packs/` en lugar de la raíz del
   repositorio, rompiendo la creación de nuevas specs vivas desde
   `templates/spec-viva.md` al archivar un dominio nuevo.
2. `_extract_constitution_gates` exportaba placeholders de plantilla con
   espacios (ej. `` `[comando, ej. npm test]` ``) como puertas reales.
3. `archive_change` no actualizaba `Estado final del cambio:` en `log.md` cuando
   conservaba el placeholder `[IN_PROGRESS | MERGED | ABANDONED]`.
4. `evidence build` adelantaba en `## 8. Unificación` que el cambio ya estaba
   archivado antes de ejecutar `change archive`, no permitía actualizar
   `tasks.md` desde `results.json` ni emitía salida JSON estructurada (`--json` /
   `--json-out`) para integración con runtimes y CI.

## 2. Qué cambia

- Corregir `REPO_ROOT = CLI_DIR.parents[2]` en `rsdd_engine.py` y
  `test_rsdd_engine.py`.
- Filtrar placeholders `[...]` / `<...>` en `_extract_constitution_gates`.
- Soportar `"tasks"` opcional en `results.json` (`_apply_task_statuses`) y
  flags `--json` / `--json-out` en `rsdd evidence build` (`Esquema C` `1.3.0`).
- Hacer el cierre honesto y atómico: `build_evidence` escribe estado previo al
  archivo en `## 8. Unificación`, y `archive_change` sella atómicamente
  `evidence.md`, `log.md` (estado y placeholders) y la checklist de cierre de
  `tasks.md`.
- Publicar `v0.6.3`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Toca `packs/toolkit/cli/`, `contracts/`, `spec/` y docs raíz |
| B. Reversibilidad | 2 | Extiende contrato público `contracts/change-manifest.v1.md` (`1.3.0`) |
| C. Incertidumbre | 0 | Bugs reales reproducidos con solución acotada |
| D. Personas | 1 | Usuarios de CLI y runtimes externos |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: `contracts/change-manifest.v1.md` (`1.3.0`).
- Rutas permitidas (opcional):
  - `contracts/`
  - `packs/toolkit/cli/`
  - `spec/`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Archivado de dominio nuevo sin spec viva previa.
  - Given un cambio con delta en un dominio nuevo que aún no tiene `spec/specs/<dom>/spec.md`
  - When se ejecuta `rsdd change archive`
  - Then crea la spec viva desde `templates/spec-viva.md` sin `FileNotFoundError`
- [VER-R11] Filtrado de placeholders en `constitution_gates`.
  - Given `CONSTITUTION.md` con `` `[comando, ej. npm test]` `` y `` `python -m unittest` ``
  - When se ejecuta `rsdd change export`
  - Then `constitution_gates` excluye el placeholder y conserva el comando real
- [VER-R11] Actualización opcional de `tasks.md` y salida JSON en `evidence build`.
  - Given `results.json` con `"tasks"` y `--json` / `--json-out`
  - When se ejecuta `rsdd evidence build`
  - Then actualiza `tasks.md`, emite el Esquema C (`1.3`) y `evidence.md` no afirma estar archivado antes de `change archive`
- [VER-R05] Cierre atómico en `change archive`.
  - Given un cambio con `log.md` con placeholder `[IN_PROGRESS | MERGED | ABANDONED]`, `evidence.md` previo al archivo y checklist de `tasks.md`
  - When se ejecuta `rsdd change archive`
  - Then sella atómicamente `log.md` (`MERGED` sin placeholders), `## 8. Unificación` en `evidence.md` y la checklist de cierre de `tasks.md`
- RNF: cero dependencias externas (`ADR-0004`) y 100% retrocompatible (`schema_version: "1.2"` en Esquema A).

## 6. Fuera de alcance de este cambio

- Empaquetado distribuible de CLI (`pipx`/`pyproject.toml`), guía brownfield y
  suite de fixtures Runtime (reservados para `v1.0.0`).
- Migradores de herramientas de terceros (se mantiene agnosticismo de R-SDD).
- Nuevo archivo `closure.md` (se resuelve con cierre atómico sobre artefactos existentes).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Se mantiene retrocompatibilidad con `Esquema A` `1.2` y `build_evidence()`?
  - Respuesta humana: Sí, `Esquema A` permanece en `"1.2"` y `build_evidence` conserva su firma/retorno `(ev_path, rescaled)`.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
