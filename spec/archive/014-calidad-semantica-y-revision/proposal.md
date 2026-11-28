# PROPOSAL — [014-calidad-semantica-y-revision] Auditoría de calidad de specs/tests y paquete de revisión

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Un validador estructural (`rsdd_check.py`) garantiza formato, enlaces y
coherencia de deltas, pero no detecta escenarios ambiguos sin umbral, tests con
"verde falso" (tautologías o funciones de test sin aserciones), fugas silenciosas
de alcance ni revisiones complacientes de Capa 3.

## 2. Qué cambia

- Nuevo requisito `[VER-R12]` en `spec/specs/verificacion/spec.md`.
- Tres capacidades deterministas y de solo lectura en `rsdd_engine.py` + `rsdd.py`
  (cero dependencias externas, `ast` + `fnmatch` de stdlib):
  1. `rsdd lint`: detecta escenarios vacíos/triviales, términos ambiguos sin
     umbral numérico en `Then`/`Descripción:` y audita tests buscando tautologías
     (`assert True`, `assertTrue(true)`...), tests Python sin aserciones (`ast`)
     y skips sin motivo.
  2. `rsdd review check-scope <id>`: verifica determinísticamente un diff Git o
     lista de archivos contra `scope.allowed_paths`, `scope.read_only_contracts`
     y solo lectura en `spec/archive/`.
  3. `rsdd review pack <id>`: compila un paquete adversarial de contexto limpio
     para Capa 3 (constitución, criterios, deltas, `diff_hash`, `check-scope` y
     5 preguntas adversariales obligatorias).
- Actualización de `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`,
  `packs/toolkit/README.md` y `spec/ROADMAP.md` (Fase 9 `DONE`).
- Publicación de `v1.4.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `packs/toolkit/cli/`, `verificacion/spec.md`, `docs/`, `docs/en/` |
| B. Reversibilidad | 1 | Reversible con esfuerzo, comandos aditivos de solo lectura |
| C. Incertidumbre | 0 | Reglas deterministas y `ast` stdlib bien definidos |
| D. Personas | 2 | Revisores, implementadores y runtimes externos |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: ninguno (comandos aditivos de solo lectura).
- Rutas permitidas (opcional):
  - `packs/toolkit/`
  - `spec/`
  - `docs/05-verificacion.md`
  - `docs/en/03-verification-evidence-and-agents.md`
  - `pyproject.toml`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`
  - `contracts/change-manifest.v1.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R12] Auditoría estática de specs y tests (`rsdd lint`).
  - Given un repositorio con escenarios triviales/ambiguos o tests con tautologías o sin aserciones
  - When se ejecuta `rsdd lint`
  - Then detecta los hallazgos por severidad (`HIGH`/`MEDIUM`/`LOW`) sin disparar falsos positivos sobre el propio repositorio R-SDD (`high == 0`, `medium == 0`)
- [VER-R12] Control de alcance y paquete adversarial (`rsdd review check-scope` y `rsdd review pack`).
  - Given un cambio con `scope.allowed_paths` y `scope.read_only_contracts`
  - When se ejecutan `rsdd review check-scope` y `rsdd review pack`
  - Then bloquea fugas de alcance o escrituras en `spec/archive/` y compila contexto limpio con checklist criterio por criterio y 5 preguntas adversariales
- RNF: cero dependencias externas (`ADR-0004`) y 100% de solo lectura.

## 6. Fuera de alcance de este cambio

- Revisión basada en LLM dentro de la CLI core.
- Ejemplo ejecutable con código/tests y publicación en PyPI (`v1.5.0`, Fase 10).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿`rsdd lint` sustituye a la revisión independiente (Capa 3)?
  - Respuesta humana: No; eleva el suelo determinista y se documentará explícitamente que no sustituye la Capa 3.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
