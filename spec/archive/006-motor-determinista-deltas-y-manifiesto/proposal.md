# PROPOSAL — [006-motor-determinista-deltas-y-manifiesto] Motor determinista de deltas, manifiesto ejecutable y conformidad

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Para que un runtime externo de agentes (o cualquier pipeline automatizado)
opere íntegramente sobre R-SDD sin parsers ad-hoc ni puentes temporales con
otros formatos, `v0.5.0` necesita 5 capacidades deterministas sobre su núcleo
Markdown:

1. Validación estricta de deltas activos (`ADDED`, `MODIFIED`, `REMOVED`) contra
   las specs vivas y detección de ciclos/roturas en `Dependencias:` de `tasks.md`.
2. Fusión y archivo automático del Paso 9 (`change archive [--dry-run]`).
3. Compilación determinista Markdown → JSON (`change export`) bajo un contrato
   público estable (`contracts/change-manifest.v1.md`).
4. Generación de `evidence.md` desde resultados reales (`evidence build`) con
   detección automática de reescalado obligatorio.
5. Verificación ejecutable de conformidad (`rsdd conformance`).

## 2. Qué cambia

- `ADR-0009`: manifiesto JSON v1 compilado desde Markdown (fuente única de
  verdad) y motor determinista en biblioteca estándar.
- Nuevo requisito `VER-R11` en `spec/specs/verificacion/spec.md`.
- Contrato público `contracts/change-manifest.v1.md` + actualización de
  `contracts/README.md` y `contracts/runtime-conformance.md`.
- Endurecimiento de `scripts/rsdd_check.py` (deltas contra specs vivas en
  `spec/changes/`, grafo acíclico de tareas y cobertura en `tasks.md`).
- Nuevo módulo `packs/toolkit/cli/rsdd_engine.py` y 4 subcomandos en
  `packs/toolkit/cli/rsdd.py` (`change export`, `change archive`,
  `evidence build`, `conformance`).
- Suites `unittest` ampliadas en `scripts/test_rsdd_check.py` y
  `packs/toolkit/cli/test_rsdd_engine.py`.
- Publicación de `v0.6.0` y congelación de nuevas features hasta completar la
  Fase 2 en proyecto real.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `scripts/rsdd_check.py`, `packs/toolkit/cli/`, `contracts/`, `spec/specs/verificacion/`, `docs/` y `README.md` |
| B. Reversibilidad | 2 | Publica contrato público `contracts/change-manifest.v1.md` |
| C. Incertidumbre | 0 | Esquemas JSON, algoritmos y tests definidos en el plan |
| D. Personas | 2 | Usuarios de CLI y creadores de runtimes externos |
| E. Exposición | 1 | Repositorio público, sin credenciales ni PII |
| **Total y nivel** | **7 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: nuevo `contracts/change-manifest.v1.md` y
  extensión de `contracts/runtime-conformance.md`.
- Riesgo global: Medio.
- Reversibilidad: Irreversible en contrato público publicado; reversible con
  esfuerzo en implementación CLI.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Validación estricta de deltas y grafo acíclico de tareas.
  - Given un cambio activo en `spec/changes/` con `ADDED` duplicado o ciclo en `tasks.md`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante; en `spec/archive/` no marca colisión de deltas ya fusionados
- [ENG-R01] Exportación determinista (`change export`) y fusión (`change archive`).
  - Given un cambio válido con deltas `ADDED`/`MODIFIED`/`REMOVED` y tareas con dependencias
  - When se exporta o se archiva
  - Then `export` ordena tareas topológicamente y `archive` fusiona los deltas en specs vivas, archiva y actualiza `STATE.md`
- [ENG-R02] Generación de evidencia (`evidence build`) con detección de reescalado.
  - Given `results.json` con riesgo observado mayor que el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`
- [ENG-R03] Conformidad ejecutable (`rsdd conformance`).
  - Given un cambio cerrado y archivado
  - When se ejecuta `rsdd conformance`
  - Then verifica specs fusionadas, `evidence.md`, `STATE.md` y devuelve `0` si es conforme
- RNF: cero dependencias externas (`ADR-0004`); Markdown sigue siendo la fuente
  única de verdad.

## 6. Fuera de alcance de este cambio

- Migradores de formatos de herramientas de terceros.
- Nuevas features en `packs/studio/` o `packs/delivery/` (congelación hasta
  completar Fase 2).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿El manifiesto JSON sustituye al Markdown?
  - Respuesta humana: No; es una compilación determinista de solo lectura (`ADR-0009`).
- [x] [Q02] ¿Se incluyen migradores de terceros en R-SDD?
  - Respuesta humana: No; cada runtime o proyecto gestiona su migración puntual fuera de R-SDD.
- [x] [Q03] ¿Estado de Fase 2 en `spec/ROADMAP.md`?
  - Respuesta humana: permanece `PENDING` con congelación de features hasta completarla.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
