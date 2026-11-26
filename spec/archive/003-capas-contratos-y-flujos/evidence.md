# EVIDENCE — [003-capas-contratos-y-flujos] Capas opcionales, contratos y flujos conversacionales

## 1. Identidad del cambio

- Cambio: `003-capas-contratos-y-flujos`.
- Nivel declarado: 2.
- Specs afectadas: `metodologia`, `verificacion` (más owners en `artefactos` y
  `agentes`).
- Referencia de spec: deltas fusionados en `spec/specs/metodologia/spec.md`
  (`MET-R09`) y `spec/specs/verificacion/spec.md` (`VER-R10`).
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-26.

## 2. Candidato congelado

- Base: `80df237`.
- Cabeza revisada: working tree tras `T07` (sin commit ni push por regla de `AGENTS.md`).
- Hash del diff: reproducible mediante `git diff 80df237`.
- Referencia de spec: `spec/specs/metodologia/spec.md` y
  `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 12 tests en 0.293s |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v030" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| MET-R09 | `rsdd_check.py --strict` sobre `Core` + inspección de `packs/delivery/` y `packs/toolkit/` | `Core` pasa con `0` errores/avisos sin requerir packs; `packs/delivery/` es 100% Markdown puro |
| VER-R10 | `test_repo_markdown_links_valid`, `test_broken_relative_link_detected` y `test_external_anchor_code_and_placeholder_links_ignored` | `unittest`: los 3 tests `ok`; `--check-links` sobre el repo: `0` errores |
| RUN-CONF-01 | Revisión de `contracts/runtime-conformance.md` contra `spec/specs/` | Entradas, 5 invariantes y salidas alineados con `AGT-R01`, `AGT-R03`, `AGT-R04`, `MET-R04`, `MET-R08` y `ART-R09` |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `spec/`, `contracts/`, `packs/`, `scripts/`, `docs/`, `README.md` y `.github/`.
- Hallazgos:
  - Ninguno bloqueante; todos los enlaces relativos del repositorio pasan `--check-links` con `0` errores.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Matriz `Core ← Delivery / Toolkit / Runtime` en monorepo `/packs/` | Bajo | `ADR-0007` | Aprobada por Roberto Lavalle |
| D02 | `--check-links` ignora bloques de código y placeholders `<...>` | Bajo | `design.md`, `test_rsdd_check.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Afecta specs, contracts, packs, scripts, docs, CI y README |
| B. Reversibilidad | 2 | 2 | Contrato público `contracts/runtime-conformance.md` |
| C. Incertidumbre | 0 | 0 | Decisiones Q01–Q03 cerradas antes de diseñar |
| D. Personas | 1 | 1 | Usuarios, contribuidores y runtimes externos |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/metodologia/spec.md` y `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-26 (`003-capas-contratos-y-flujos`).
- Cambio archivado en: `spec/archive/003-capas-contratos-y-flujos/`.
- Versión / changelog: `VERSION` (`0.3.0`) y `CHANGELOG.md` (`## [0.3.0]`).
