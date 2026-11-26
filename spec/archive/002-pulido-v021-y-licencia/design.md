# DESIGN — [002-pulido-v021-y-licencia] Pulido v0.2.1 y licencia MIT

## 1. Enfoque técnico elegido

Corrección incremental y compatible (`PATCH` `0.2.1`) sobre el contrato de
`v0.2.0`:

1. Afinar `ART-R09`, `ART-R10` y `VER-R08` en las specs vivas para reflejar el
   flujo real en Git y evitar falsos positivos en `DRAFT`/`CLARIFYING`.
2. Formalizar `ADR-0005` (artefacto `evidence.md`) y `ADR-0006` (licencia MIT).
3. Eliminar la tabla duplicada de riesgo observado en `templates/proposal.md`
   manteniendo una única fuente de verdad por nivel (`evidence.md` en N2+,
   `log.md` en N1).
4. Endurecer `scripts/rsdd_check.py` inspeccionando la sección real de
   `Matriz de aceptación`, fechas de sincronización y archivos de `archive/`,
   respaldado por una suite `unittest` sin dependencias externas.

## 2. Alternativas descartadas

- **Reescribir `spec/archive/001-evidencia-ejecutable/`**: descartada para
  respetar la inmutabilidad del archivo (`ART-R06`).
- **Usar `pytest` para los tests del validador**: descartada por `ADR-0004`
  (solo biblioteca estándar).
- **Doble licencia CC BY 4.0 + MIT**: descartada por complejidad innecesaria frente
  a MIT única.

## 3. Puertos, adaptadores y contratos

- El validador `scripts/rsdd_check.py` mantiene exactamente la misma CLI
  (`--spec-dir`, `--root`, `--strict`) y códigos de salida (`0`/`1`).
- Los archivos históricos de `v0.1.0` en `spec/archive/` (sin `evidence.md`)
  siguen siendo válidos; `evidence.md` solo se valida en `archive/` cuando existe.

## 4. Modelo de datos, migraciones e idempotencia

- No hay cambios incompatibles de formato: `templates/proposal.md` elimina una
  sección redundante de cierre; propuestas ya archivadas con ella siguen siendo
  válidas.

## 5. Seguridad, privacidad y observabilidad

- `LICENSE` contiene únicamente el texto estándar MIT y el nombre del autor
  (`Roberto Lavalle`). Sin secretos ni datos personales sensibles.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: que la validación estricta de `Matriz de aceptación` falle en algún
  ejemplo o plantilla existente. Mitigación: probar con `unittest`, `spec --strict`,
  `examples/minimal/spec` e `init-rsdd.ps1`.
- Plan de rollback: revertir los cambios en `scripts/`, `templates/` y `docs/`
  (la publicación de `LICENSE` no se revierte una vez publicada).
