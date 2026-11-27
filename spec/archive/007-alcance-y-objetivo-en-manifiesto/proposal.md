# PROPOSAL — [007-alcance-y-objetivo-en-manifiesto] Alcance y objetivo en manifiesto ejecutable

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Durante la auditoría de migración real de **Speklay** (Fase 2), se detectó que
`contracts/change-manifest.v1.md` (`v0.6.0`) no exporta `objective` ni el
alcance de rutas (`allowed_paths` y `read_only_contracts`), obligando a los
runtimes externos a inventar archivos laterales (`scope.yaml`) o parsers ad-hoc
de Markdown para hacer cumplir el mínimo privilegio de escritura (`AGT-R04`).

## 2. Qué cambia

- Añadir campos opcionales en `templates/proposal.md` (`Rutas permitidas` y
  `Contratos de solo lectura`).
- Extender `contracts/change-manifest.v1.md` a `1.1.0` (`schema_version: "1.1"`)
  con `objective` y `scope: { allowed_paths, read_only_contracts }`.
- Actualizar `packs/toolkit/cli/rsdd_engine.py` (`export_change_manifest`) de
  forma 100% retrocompatible (devuelve `[]` si no se declaran rutas).
- Actualizar `VER-R11` en `spec/specs/verificacion/spec.md` y ampliar
  `packs/toolkit/cli/test_rsdd_engine.py`.
- Publicar `v0.6.1`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Toca `templates/`, `contracts/`, `rsdd_engine.py` y `verificacion/spec.md` |
| B. Reversibilidad | 2 | Extiende contrato público `contracts/change-manifest.v1.md` |
| C. Incertidumbre | 0 | Hallazgo real concreto con esquema definido |
| D. Personas | 1 | Usuarios de CLI y runtimes externos |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: `contracts/change-manifest.v1.md` (extensión retrocompatible `1.1.0`).
- Rutas permitidas (opcional): `templates/proposal.md`, `contracts/`, `packs/toolkit/cli/`, `spec/`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Exportación de `objective` y `scope` en `change export`.
  - Given un `proposal.md` con `## 1. Por qué` y rutas opcionales declaradas
  - When se ejecuta `rsdd change export`
  - Then devuelve `schema_version: "1.1"`, `objective` y `scope` con `allowed_paths` y `read_only_contracts`
- [ENG-R04] Retrocompatibilidad sin rutas declaradas.
  - Given un `proposal.md` antiguo sin `Rutas permitidas` ni `Contratos de solo lectura`
  - When se ejecuta `rsdd change export`
  - Then devuelve `allowed_paths: []` y `read_only_contracts: []` sin error
- RNF: cero dependencias externas (`ADR-0004`).

## 6. Fuera de alcance de este cambio

- Nuevas features fuera de este hallazgo real de Fase 2.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Los nuevos campos en `proposal.md` son obligatorios o opcionales?
  - Respuesta humana: Opcionales, para mantener 100% retrocompatibilidad.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
