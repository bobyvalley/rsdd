# EVIDENCE — [001-evidencia-ejecutable]

## 1. Identidad del cambio

- Cambio: `001-evidencia-ejecutable`.
- Nivel declarado: 2.
- Specs afectadas: `artefactos`, `metodologia`, `verificacion`, `agentes`.
- Referencia de spec: deltas de este cambio y specs vivas fusionadas al cerrar.
- Responsable: agente de evolución R-SDD.
- Fecha de cierre: 2026-11-26.

## 2. Candidato congelado

- Base: `52808be`.
- Cabeza revisada: commit de cierre de `001-evidencia-ejecutable`.
- Hash del diff: `git diff 52808be..<commit-de-cierre>` (reproducible desde el
  historial).
- Referencia de spec: `spec/specs/*/spec.md` tras fusionar los deltas.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y hay que repetir la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Estructura normativa | `python scripts/rsdd_check.py --spec-dir spec --strict` | Pendiente antes del cierre |
| Ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | Pendiente antes del cierre |
| Enlaces y coherencia | Revisión de README, docs, plantillas y AGENTS | Pendiente antes del cierre |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| ART-R09 | `evidence.md` contiene candidato, puertas, matriz, revisión, riesgo observado y unificación | Este documento |
| ART-R10 | Specs vivas y `STATE.md` declaran fecha y cambio de sincronización | Specs fusionadas y `STATE.md` |
| MET-R08 | El riesgo observado se registra y no puede bajar el nivel | Sección 7 de este documento |
| VER-R08 | Cada criterio tiene verificación y evidencia | Tabla de esta sección |
| VER-R09 | Hallazgos con ID, evidencia y disposición | Sección 5 de este documento |
| AGT-R07 | Supuestos materiales registrados con riesgo y decisión | `log.md` y sección 6 |

## 5. Revisión independiente

- Revisor: revisión de coherencia del agente de evolución; sin contexto de
  conversación.
- Alcance: spec, deltas, plantillas, docs, ejemplo, validador y changelog.
- Hallazgos:
  - H01 (MEDIUM, VER-R09): la evidencia debe declarar que su validez caduca si el
    candidato cambia. Disposición: aceptado e incorporado en la sección 2.
  - H02 (LOW, ART-R10): la sincronización debe ser verificable en `STATE.md` y en
    cada spec viva. Disposición: aceptado e incorporado en los requisitos.
- Resultado: aprobado tras aplicar H01 y H02.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | La evidencia se separa de `log.md` | Bajo | Secciones de este documento | Aceptada |
| D02 | Los hashes son recomendados; se aceptan referencias inmutables | Bajo | Sección 2 | Aceptada |
| D03 | El riesgo observado nunca rebaja el nivel | Medio | MET-R08 | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Afecta a cuatro dominios y al kit completo |
| B. Reversibilidad | 1 | 1 | Reversible con migración documental |
| C. Incertidumbre | 1 | 1 | Sin dudas abiertas tras aclarar |
| D. Personas | 1 | 1 | Afecta a usuarios y agentes del método |
| E. Exposición | 1 | 1 | Sin seguridad, datos personales ni pagos |

- Nivel observado: 2. Nivel final: 2. No hay reescalado.
- Regla aplicada: el nivel nunca baja; si B=2 o E=2, se aplica override.

## 8. Unificación

- Deltas fusionados en `spec/specs/artefactos/spec.md`,
  `spec/specs/metodologia/spec.md`, `spec/specs/verificacion/spec.md` y
  `spec/specs/agentes/spec.md`.
- `spec/STATE.md` actualizado con la sincronización y sin cambios activos.
- Cambio archivado en `spec/archive/001-evidencia-ejecutable/`.
- `VERSION` y `CHANGELOG.md` actualizados a `0.2.0`.
