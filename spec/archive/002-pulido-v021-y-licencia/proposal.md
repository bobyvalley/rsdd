# PROPOSAL — [002-pulido-v021-y-licencia] Pulido v0.2.1 y licencia MIT

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-26 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

La revisión independiente de `v0.2.0` detectó varios puntos de fricción y deuda
técnica que conviene resolver antes de validar el método en proyectos reales:

1. Falta una licencia formal (`P01` en `STATE.md`), lo que frena la adopción
   pública pese a la intención abierta del repositorio.
2. `rsdd_check.py` exige `evidence.md` incluso en propuestas Nivel 2 en estado
   `DRAFT`/`CLARIFYING`, y valida la matriz de aceptación buscando cualquier `|`
   en todo el documento en lugar de inspeccionar la sección real.
3. No existe una suite de tests automatizada para `rsdd_check.py`.
4. Hay duplicación de la tabla de riesgo observado entre `proposal.md` y
   `evidence.md`, y pequeñas desalineaciones en `VER-R08`, `ART-R09`, `ART-R10`,
   `docs/12-evidencia-ejecutable.md` y `.github/PULL_REQUEST_TEMPLATE.md`.
5. Faltan las ADRs `0005` (evidencia como artefacto separado) y `0006` (licencia).

## 2. Qué cambia

- Adopción de la licencia **MIT** (`LICENSE`, `README.md`, `CONTRIBUTING.md`,
  `spec/PROJECT.md`, `spec/STATE.md` y `ADR-0006`).
- Creación de `ADR-0005` documentando `evidence.md` como artefacto obligatorio.
- Ajustes normativos en `spec/specs/artefactos/spec.md` (`ART-R09`, `ART-R10`)
  y `spec/specs/verificacion/spec.md` (`VER-R08`).
- Eliminación de la tabla duplicada de riesgo observado en `templates/proposal.md`
  y en el ejemplo mínimo.
- Aclaraciones en `docs/12-evidencia-ejecutable.md` y actualización de
  `.github/PULL_REQUEST_TEMPLATE.md`.
- Mejora de `scripts/rsdd_check.py` + suite `scripts/test_rsdd_check.py` + CI en
  `.github/workflows/rsdd.yml`.
- Publicación de `v0.2.1`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca specs normativas, docs, plantillas, scripts, CI, ejemplo y raíz |
| B. Reversibilidad | 2 | Publicar `LICENSE` MIT en un repositorio público es irreversible |
| C. Incertidumbre | 0 | Decisiones Q01–Q03 resueltas explícitamente |
| D. Personas | 1 | Afecta a usuarios y contribuidores del método |
| E. Exposición | 1 | Repositorio público, sin credenciales ni datos personales |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `artefactos`, `verificacion`.
- Contratos públicos afectados: formato de `templates/proposal.md`, reglas del
  validador `scripts/rsdd_check.py` y licencia del repositorio.
- Riesgo global: Medio.
- Reversibilidad: Irreversible en la licencia publicada; reversible con
  esfuerzo en el resto de artefactos.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [ART-R09] Evidencia exigible antes de revisión/cierre, no en `DRAFT`/`CLARIFYING`.
  - Given un cambio Nivel 2 en estado `DRAFT` sin `evidence.md`
  - When se ejecuta `rsdd_check.py`
  - Then emite aviso pero no error; en `APPROVED` sin `evidence.md` emite error
- [ART-R10] Formato unificado de sincronización y fecha `YYYY-MM-DD` verificada.
  - Given una spec viva sin fecha `YYYY-MM-DD` en `Última sincronización`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error estructural
- [VER-R08] Matriz de aceptación validada en su propia sección.
  - Given un `evidence.md` con tabla en otras secciones pero `Matriz de aceptación` vacía
  - When se ejecuta `rsdd_check.py`
  - Then reporta error en la matriz de aceptación
- [Q01] Licencia MIT publicada y `P01` cerrada.
  - Given la decisión humana de adoptar MIT
  - When se cierra el cambio
  - Then existe `LICENSE` con MIT a nombre de Roberto Lavalle y `P01` desaparece de `STATE.md`
- RNF: `scripts/test_rsdd_check.py` usa solo biblioteca estándar (`unittest`) y
  ejecuta en menos de 2 segundos.

## 6. Fuera de alcance de este cambio

- Traducción al inglés (`P02`).
- Reescritura del archivo histórico `spec/archive/001-evidencia-ejecutable/`.
- Creación de una CLI independiente.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Licencia formal del repositorio?
  - Respuesta humana: **MIT** (`Copyright (c) 2026 Roberto Lavalle`).
- [x] [Q02] ¿Qué hacer con `spec/archive/001-evidencia-ejecutable/evidence.md`?
  - Respuesta humana: dejarlo inmutable (`ART-R06`) y registrar la lección en `002/log.md`.
- [x] [Q03] ¿Qué hacer con la referencia a "Speklay" en `spec/STATE.md`?
  - Respuesta humana: generalizarla a proyecto real.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-26 | Nivel: 2.
