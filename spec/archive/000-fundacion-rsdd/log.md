# LOG — 000-fundacion-rsdd

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-26: se adopta el nombre **R-SDD** y el tagline "la ceremonia crece con
  el riesgo" por claridad y alineación con el repositorio.
- 2026-11-26: se separa `/spec` (normativo) de `/docs` (informativo) para evitar
  contradicciones y permitir verificación determinista.
- 2026-11-26: se usa Python estándar para el validador; no se añaden
  dependencias externas.
- 2026-11-26: el ejemplo mínimo usa autenticación y bloqueo de cuenta por ser un
  caso fácil de explicar y con override de seguridad (E=2).

## Desviaciones respecto al plan original

- 2026-11-26: **Línea base sin deltas**. Al no existir specs vivas previas, la
  fundación crea directamente las specs normativas en lugar de escribir deltas
  `ADDED` para cada requisito. Se registra como desviación consciente: el estado
  anterior era "vacío" y no había spec viva que modificar. A partir de `v0.1.0`
  todo cambio de método usa deltas.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- 2026-11-26: licencia pendiente de decisión (`STATE.md` P01). No bloquea la
  fundación, pero sí la reutilización por terceros.
- 2026-11-26: traducción al inglés pendiente (`STATE.md` P02). Se pospone hasta
  validar el método.
- 2026-11-26: el validador cubre estructura, IDs, escenarios, tareas y preguntas
  abiertas; no valida enlaces ni coherencia semántica completa.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Puertas Capa 1: `python scripts/rsdd_check.py --spec-dir spec --strict` y
  `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` ejecutados.
- Capa 2: escenarios de la propuesta verificados por revisión y por el ejemplo.
- Capa 3: revisión de coherencia spec/docs/templates/example.
- Fusión y archivo: 2026-11-26, carpeta movida a
  `/spec/archive/000-fundacion-rsdd/`.
