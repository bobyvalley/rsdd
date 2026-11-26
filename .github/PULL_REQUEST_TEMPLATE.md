## Qué cambia

<!-- Resumen en 1-3 líneas. -->

## Cambio R-SDD

- ID del cambio: `NNN-slug` (o `N/A` para Nivel 0)
- Nivel: `0` | `1` | `2` | `3`
- Dominios afectados:
- ¿Override B=2 o E=2?: `Sí` | `No`

## Checklist

- [ ] La spec normativa está actualizada (si cambia comportamiento).
- [ ] Docs, plantillas y ejemplo son coherentes con la spec.
- [ ] En Nivel 2+, `evidence.md` completo (candidato, matriz, hallazgos y riesgo observado).
- [ ] Fechas de sincronización actualizadas en specs vivas y `spec/STATE.md`.
- [ ] `python scripts/rsdd_check.py --spec-dir spec --strict` en verde.
- [ ] `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` en verde.
- [ ] `CHANGELOG.md` y `VERSION` actualizados si aplica.
- [ ] Sin secretos, credenciales ni datos reales.
- [ ] Sin enlaces relativos rotos.

## Riesgos y reversibilidad

<!-- Qué puede salir mal y cómo se revierte. -->

## Evidencia de verificación

<!-- Comandos ejecutados y resultado. -->
