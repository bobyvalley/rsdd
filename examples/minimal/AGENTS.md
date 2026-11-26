# Instrucciones para agentes — Proyecto Turnos

Este repositorio sigue R-SDD. La especificación normativa vive en `/spec`.

## Arranque

1. Lee `spec/CONSTITUTION.md` y `spec/STATE.md`.
2. Identifica los dominios afectados y lee solo sus specs en
   `spec/specs/<dominio>/spec.md`.
3. Clasifica el trabajo con los ejes A–E. Si B=2 o E=2, aplica mínimo Nivel 2.

## Reglas

- Nivel 1+: trabaja dentro de `spec/changes/<id>/`.
- Nivel 2+: no escribas código de producción sin aprobación humana de propuesta,
  diseño y deltas.
- Nivel 2+: completa `evidence.md` con candidato, matriz, hallazgos y riesgo
  observado antes de cerrar.
- Una tarea cada vez; ejecuta las puertas antes de marcar `DONE`.
- No modifiques specs ni tests de aceptación para hacer pasar una prueba.
- No introduzcas secretos ni datos reales.

## Puertas del proyecto

```bash
npm run lint
npm test
npm run test:int
npm run arch
gitleaks detect
```

## Salida

Reporta `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` o `BLOCKED`, con puertas
ejecutadas, referencia a `evidence.md`, archivos modificados y siguiente acción.
