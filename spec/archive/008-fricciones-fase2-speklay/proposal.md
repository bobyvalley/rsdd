# PROPOSAL — [008-fricciones-fase2-speklay] Correcciones de fricciones reales de Fase 2

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Tras completar la migración de **Speklay** a R-SDD `v0.6.1` (Fase 2), se
registraron cuatro fricciones reales de integración con runtimes externos:

1. `change export` solo parseaba `Rutas permitidas` y `Contratos de solo lectura`
   en una línea, devolviendo `[]` cuando se escribían como listas multilínea.
2. `change archive` actualizaba la fecha de sincronización en `spec/STATE.md`
   pero no limpiaba la fila del cambio archivado en `## 1. Cambios activos`.
3. El manifiesto `change-manifest.v1` no incluía explícitamente los criterios
   de aceptación (`## 5`) ni los elementos fuera de alcance (`## 6`) para la
   revisión independiente.
4. `contracts/runtime-conformance.md` no explicitaba la precondición de que el
   commit base del worktree ya contenga los artefactos aprobados de
   `spec/changes/<id>/` antes de lanzar al implementador.

## 2. Qué cambia

- Soporte de listas multilínea en `_extract_path_list` y limpieza de
  `## 1. Cambios activos` en `STATE.md` al ejecutar `change archive`.
- Extensión retrocompatible `1.2.0` (`schema_version: "1.2"`) de
  `contracts/change-manifest.v1.md` y `export_change_manifest` añadiendo
  `acceptance_criteria` y `out_of_scope` (devolviendo `[]` si se omiten).
- Precondición de commit base con el cambio aprobado en
  `contracts/runtime-conformance.md` (`0.4`).
- Higiene de `_clean_modified_block` para `Motivo del cambio:` multilínea.
- Publicación de `v0.6.2`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Toca `contracts/`, `packs/toolkit/cli/`, `spec/` y docs raíz |
| B. Reversibilidad | 2 | Extiende contratos públicos `change-manifest.v1.md` y `runtime-conformance.md` |
| C. Incertidumbre | 0 | Fricciones reales concretas con solución acotada |
| D. Personas | 1 | Usuarios de CLI y runtimes externos |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: `contracts/change-manifest.v1.md` (`1.2.0`) y
  `contracts/runtime-conformance.md` (`0.4`).
- Rutas permitidas (opcional):
  - `contracts/`
  - `packs/toolkit/cli/`
  - `spec/`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/multi-repo-guide.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Exportación de `scope` multilínea, `acceptance_criteria` y `out_of_scope` en `change export`.
  - Given un `proposal.md` con listas multilínea en `scope` y secciones `## 5` y `## 6`
  - When se ejecuta `rsdd change export`
  - Then devuelve `schema_version: "1.2"`, las rutas multilínea, `acceptance_criteria` y `out_of_scope` (o `[]` si se omiten)
- [VER-R05] Limpieza de tabla `## 1. Cambios activos` en `STATE.md` al archivar.
  - Given un `STATE.md` con el cambio activo en `## 1. Cambios activos`
  - When se ejecuta `rsdd change archive`
  - Then elimina su fila y restaura `| — | — | — | — | — | Ninguno |` si no quedan cambios activos
- [VER-R10] Precondición de commit base en `contracts/runtime-conformance.md`.
  - Given un runtime externo que lanza un implementador en worktree aislado
  - When consulta `contracts/runtime-conformance.md`
  - Then encuentra la precondición obligatoria de commit base con el cambio aprobado
- RNF: cero dependencias externas (`ADR-0004`) y 100% retrocompatible.

## 6. Fuera de alcance de este cambio

- Mapeo automático de `tasks.md` al pipeline interno de runtimes externos.
- Empaquetado distribuible de la CLI (reservado para `v1.0.0`).
- Nuevas features fuera de las fricciones reales de Fase 2.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Los nuevos campos `acceptance_criteria` y `out_of_scope` son retrocompatibles?
  - Respuesta humana: Sí, aditivos en `schema_version: "1.2"` con `[]` por defecto.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
