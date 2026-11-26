<!-- R-SDD · Plantilla: delta de spec · Nivel: 2+ (y 1 si altera spec) -->

# DELTA DE SPEC — Cambio [NNN-slug] sobre dominio: [dominio]

Spec viva base: `/spec/specs/[dominio]/spec.md`

## ADDED (requisitos y RNF nuevos)

### [DOM-R09] [Título del nuevo requisito]

- Escenario: [nombre]
  - Given [...]
  - When [...]
  - Then [...]
- RNF asociado: [si aplica].

## MODIFIED (versión completa del requisito modificado)

### [DOM-R03] [Título actualizado]

Motivo del cambio: [1 línea].

- Escenario: [versión completa y definitiva del escenario]
  - Given [...]
  - When [...]
  - Then [...]

## REMOVED (requisitos eliminados)

- `[DOM-R02]` [Título]: eliminado porque [motivo explícito y referencia a
  decisión o ADR].

## Reglas

- `MODIFIED` incluye la versión completa y definitiva, no un diff parcial.
- `REMOVED` siempre justifica el motivo.
- Al cerrar el cambio, estos bloques se fusionan en la spec viva.
