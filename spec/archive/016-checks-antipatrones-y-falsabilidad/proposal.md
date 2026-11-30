<!-- R-SDD — Cambio 016 — Nivel 2 -->

# PROPOSAL — 016-checks-antipatrones-y-falsabilidad

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-11-30
Aprobado por: Roberto Lavalle (2026-11-30)

## 1. Por qué

R-SDD ya documenta sus invariantes (`INV-05`, `VER-R08`, `VER-R12`) y antipatrones en `docs/08-antipatrones.md`, pero tres reglas clave carecían de comprobación determinista ejecutable y una regla crítica estaba implícita:

1. **Compuertas declaradas sin ejecución**: `validate_evidence_file` solo comprobaba placeholders genéricos, sin exigir comando real y resultado ejecutado sin fallo en cada fila de `## 3. Puertas deterministas`.
2. **Autorrevisión presentada como independiente (`INV-05`)**: ni `rsdd_check.py` ni `evidence build` comprobaban que `Responsable` (`implementer`) y `Revisor` (`review.reviewer`) fueran identidades distintas.
3. **Deriva de spec durante BUILD**: `rsdd review check-scope` bloqueaba `spec/archive/`, `read_only_contracts` y rutas fuera de `allowed_paths`, pero no marcaba como violación explícita la modificación de `spec/specs/` o de `proposal.md`/`design.md`/deltas durante la implementación (`SPEC-DRIFT-DURING-BUILD`).
4. **Regla de falsabilidad**: convenía explicitar en docs y en `rsdd review pack` que un criterio de aceptación que no puede fallar no se admite.

## 2. Qué cambia

- `scripts/rsdd_check.py`: checks deterministas de tabla de puertas ejecutables (cuando `check_pending=True`) y separación de roles `Responsable != Revisor` (`INV-05`).
- `packs/toolkit/cli/rsdd_engine.py` y `rsdd.py`:
  - `build_evidence_with_summary`: soporte opcional de `"implementer"` y `"exit_code"` en `Esquema B`/`C`, rechazo de autorrevisión y puertas sin comando ejecutable.
  - `check_diff_scope` y `rsdd review check-scope`: detección de `SPEC-DRIFT-DURING-BUILD`, flag `--allow-spec-drift` y campo `"code"` en cada violación.
  - `ADVERSARIAL_REVIEW_QUESTIONS`: 6.ª pregunta adversarial sobre falsabilidad.
- Documentación (`docs/08-antipatrones.md`, `docs/12-evidencia-ejecutable.md`, `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `contracts/change-manifest.v1.md`, `packs/toolkit/README.md`) y plantilla (`templates/evidence.md`).
- Limpieza de tests duplicados en `packs/toolkit/cli/test_rsdd_engine.py` + nuevos tests unitarios y CLI.
- Release `1.6.0` (`VERSION`, `pyproject.toml`, `CHANGELOG.md`, `spec/ROADMAP.md`, `README.md`, `README.en.md`).

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca validador, CLI/motor, docs, plantilla y contrato `change-manifest.v1.md` |
| B. Reversibilidad | 1 | Cambios aditivos y retrocompatibles con `001`–`015` y `1.x` |
| C. Incertidumbre | 1 | Requiere cuidar retrocompatibilidad con archivos históricos |
| D. Personas | 1 | Afecta a usuarios y runtimes `Runtime-Compliant` |
| E. Exposición | 1 | Sin secretos ni cambios destructivos; eleva rigor de CI |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Rutas permitidas (opcional): `scripts/`, `packs/toolkit/`, `contracts/`, `docs/`, `templates/`, `spec/`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`, `pyproject.toml`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`.

## 5. Criterios de aceptación

- [AC-01] Given un `evidence.md` cerrado (`check_pending=True`) con una puerta sin comando ejecutable, pendiente o fallida (`FAIL` / `exit!=0`), When se ejecuta `validate_evidence_file` / `close-check` / `conformance`, Then reporta error bloqueante; y los 15 archivos históricos `001`–`015` siguen pasando sin regresiones.
- [AC-02] Given un `evidence.md` o una llamada a `evidence build` donde `Responsable` (`implementer`) y `Revisor` (`review.reviewer`) son idénticos tras normalizar, When se valida o construye la evidencia, Then falla determinísticamente por violar `INV-05`.
- [AC-03] Given un diff que toca `spec/specs/` o `proposal.md`/`design.md`/`specs/` del cambio activo durante BUILD, When se ejecuta `rsdd review check-scope <id>`, Then reporta `SPEC-DRIFT-DURING-BUILD` con código de salida `1` (permitiendo `tasks.md`/`log.md`/`evidence.md` y respetando `--allow-spec-drift`).
- [AC-04] Given `rsdd review pack <id>` y las guías actualizadas (`docs/08-antipatrones.md`, `docs/12-evidencia-ejecutable.md`, `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`), When se inspeccionan, Then incluyen la regla de falsabilidad, 6 preguntas adversariales y el antipatrón de deriva de spec.
- [AC-05] Given el repositorio completo en `1.6.0`, When se ejecutan `rsdd_check.py --strict --check-links`, `state sync --check`, `lint`, `conformance` y las 5 suites `unittest`, Then todos pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Caducidad temporal de enlaces externos (180 días).
- Etiquetas de madurez (`experimental`/`reproduced`) por requisito.

## 7. Preguntas abiertas

Ninguna.
