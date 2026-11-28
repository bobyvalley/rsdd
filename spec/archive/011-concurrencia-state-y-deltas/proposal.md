# PROPOSAL — [011-concurrencia-state-y-deltas] Concurrencia multi-PR y sincronización determinista de STATE.md

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

En equipos con varios PRs paralelos, editar manualmente `spec/STATE.md` en cada
cambio genera conflictos de merge frecuentes y dos cambios activos pueden
añadir o modificar el mismo requisito `DOM-RXX` sin aviso temprano hasta el
Paso 9 (`change archive`).

## 2. Qué cambia

- Nuevo subcomando `rsdd state sync [--spec-dir spec] [--check] [--json]` y
  función `sync_state()` en `rsdd_engine.py`: reconstruyen determinísticamente
  `## 1. Cambios activos` (tabla + lista de archivados) desde `spec/changes/` y
  `spec/archive/`, preservando intactas las secciones humanas `## 2` a `## 6`.
- Integración de `sync_state` en `archive_change` para mantener `STATE.md`
  sincronizado incluso cuando un PR nunca lo editó manualmente.
- Detección de colisiones entre cambios activos concurrentes en
  `scripts/rsdd_check.py`: `ERROR` en colisión `ADDED` y `WARN` en solapamiento
  `MODIFIED`/`REMOVED`.
- Actualización de `ART-R05`, `VER-R11`, `docs/07-escenarios.md` y
  `spec/ROADMAP.md` (Fases 6–8).
- Publicación de `v1.1.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `scripts/`, `packs/toolkit/`, `spec/specs/artefactos/`, `verificacion/` y `docs/` |
| B. Reversibilidad | 1 | Reversible con esfuerzo, 100% retrocompatible con `1.0.0` |
| C. Incertidumbre | 0 | Reglas deterministas claras |
| D. Personas | 2 | Equipos multi-PR y usuarios de CLI |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `artefactos`, `verificacion`.
- Contratos públicos afectados: ninguno (extensiones retrocompatibles).
- Rutas permitidas (opcional):
  - `scripts/`
  - `packs/toolkit/`
  - `spec/`
  - `docs/07-escenarios.md`
  - `pyproject.toml`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`
  - `contracts/change-manifest.v1.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [ART-R05] Reconstrucción determinista de `STATE.md` con `rsdd state sync`.
  - Given dos cambios activos en `spec/changes/` y uno en `spec/archive/` con `STATE.md` desfasado
  - When se ejecuta `rsdd state sync --check` y luego `rsdd state sync`
  - Then `--check` devuelve código `1`, `state sync` reconstruye `## 1. Cambios activos` preservando `## 2`–`## 6`, y un nuevo `--check` devuelve `0`
- [VER-R11] Detección de colisiones entre cambios activos concurrentes.
  - Given dos cambios activos que declaran `ADDED` para el mismo `DOM-RXX` o modifican el mismo `DOM-RXX`
  - When se ejecuta `rsdd_check.py`
  - Then reporta `ERROR` en colisión `ADDED` y `WARN` en solapamiento `MODIFIED`/`REMOVED`
- [VER-R05] Cierre en modo concurrente sin edición manual previa de `STATE.md`.
  - Given un PR cerrado con `change archive` que nunca editó `STATE.md` antes
  - When se ejecuta `rsdd change archive`
  - Then `STATE.md` queda sincronizado automáticamente en `## 1` y `## 2`
- RNF: cero dependencias externas (`ADR-0004`) y 100% retrocompatible con `1.0.0`.

## 6. Fuera de alcance de este cambio

- Métricas ejecutables (`rsdd metrics`, reservado para `v1.2.0`).
- Publicación en PyPI y ejemplo ejecutable con código (reservados para `v1.3.0`).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿`rsdd state sync` sobrescribe notas humanas en `## 2`–`## 6`?
  - Respuesta humana: No, solo regenera `## 1. Cambios activos` y cabeceras de sincronización.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
