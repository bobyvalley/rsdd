# 14. Adopción en proyectos existentes (brownfield)

Adoptar **R-SDD** en un proyecto que ya tiene código en producción, tests y
documentación dispersa no exige reescribir todo desde cero ni detener la
entrega. Esta guía describe un camino incremental, agnóstico de herramientas y
libre de inventar requisitos retroactivos.

---

## 1. Principios para código heredado

1. **No inventes verdad retroactiva**: documenta en `/spec/specs/` únicamente el
   comportamiento que puedes comprobar en código o tests existentes.
2. **Separa histórico crudo de specs vivas**: si vienes de carpetas antiguas de
   requisitos, actas o diseños dispersos, muévelos como referencia de solo
   lectura a `spec/archive/000-baseline/` y no los mezcles con `/spec/specs/`.
3. **Consolida por dominios de negocio (8–12 dominios)**: evita crear una spec
   viva por cada archivo o micro-módulo. Agrupa por capacidades de dominio
   cohesivas (`auth`, `billing`, `runs`, `workspaces`, etc.).

---

## 2. Procedimiento en 5 pasos

### Paso 1 — Detectar stack e inicializar `/spec`

```bash
python packs/toolkit/cli/rsdd.py detect --root .
python packs/toolkit/cli/rsdd.py init --target . --profile standard
```

Usa la salida de `rsdd detect` para completar `spec/CONSTITUTION.md` con tus
**puertas deterministas reales** (build, tests, tipado y lint que ya existen en
tu CI). Si `rsdd lint` detecta deuda heredada en tests antiguos, congélala sin
bloquear CI mediante el **trinquete (*ratchet*)**:

```bash
python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root . --update-baseline spec/lint-baseline.json
python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root . --baseline spec/lint-baseline.json
```

La deuda heredada registrada en el baseline no rompe CI, pero **cualquier
hallazgo nuevo sí falla**, y `--update-baseline` solo permite bajar o mantener
el listón (`VER-R12`).

### Paso 2 — Archivar el histórico previo como baseline

Si existen documentos heredados:

1. Colócalos en `spec/archive/000-baseline/legacy/` (o carpeta equivalente).
2. Añade un `spec/archive/000-baseline/log.md` breve con `Estado final del cambio: MERGED`
   indicando qué se congeló como punto de partida.

### Paso 3 — Curar las specs vivas iniciales

Por cada dominio prioritario, crea `spec/specs/<dominio>/spec.md` a partir de
[`templates/spec-viva.md`](../templates/spec-viva.md):

- Usa IDs estables (`AUTH-R01`, `BILL-R01`, ...).
- Redacta escenarios `Given / When / Then` verificables contra los tests reales.
- Marca con `Última sincronización: YYYY-MM-DD (000-baseline)`.

### Paso 4 — Ejecutar el primer cambio Nivel 2

Antes de tocar más histórico, valida el circuito completo con un cambio real:

1. `rsdd change new <slug> --level 2 --domains <dominio>`
2. Completa `proposal.md` (con `Rutas permitidas` explícitas) y `design.md`.
3. Implementa, pasa puertas deterministas, genera `evidence.md` y cierra con
   `rsdd change archive <id>`.

### Paso 5 — Verificar integridad

```bash
python scripts/rsdd_check.py --spec-dir spec --strict --check-links
```

---

## 3. Qué evitar en proyectos brownfield

- **No** convertir 300 tickets o documentos antiguos en 300 specs vivas.
- **No** bajar el listón de las puertas deterministas para "adaptarlas" a un
  cambio concreto.
- **No** mantener dos fuentes de verdad en paralelo una vez migrado el dominio.

Siguiente lectura: [`15-migracion-v1.md`](15-migracion-v1.md).
