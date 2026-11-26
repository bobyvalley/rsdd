# Kit de plantillas R-SDD

Plantillas en Markdown puro para copiar dentro de `/spec`. Sustituye los campos
entre corchetes `[...]` por los datos reales y elimina las secciones que no
apliquen a tu nivel.

## Índice

| Plantilla | Destino | Nivel | Propósito |
|---|---|---|---|
| [`constitution.md`](constitution.md) | `spec/CONSTITUTION.md` | Todos | Reglas obligatorias y recomendadas |
| [`project.md`](project.md) | `spec/PROJECT.md` | Todos | Problema, usuarios y outcomes |
| [`state.md`](state.md) | `spec/STATE.md` | Todos | Estado actual y siguiente acción |
| [`glossary.md`](glossary.md) | `spec/GLOSSARY.md` | 1+ | Lenguaje ubicuo |
| [`roadmap.md`](roadmap.md) | `spec/ROADMAP.md` | 2–3 | Fases e hitos |
| [`spec-viva.md`](spec-viva.md) | `spec/specs/<dominio>/spec.md` | Todos | Verdad actual del dominio |
| [`proposal.md`](proposal.md) | `spec/changes/<id>/proposal.md` | 1+ | Por qué, qué y clasificación A–E |
| [`delta-spec.md`](delta-spec.md) | `spec/changes/<id>/specs/<dominio>/spec.md` | 2+ | Deltas ADDED/MODIFIED/REMOVED |
| [`design.md`](design.md) | `spec/changes/<id>/design.md` | 2+ | Diseño técnico y rollback |
| [`tasks.md`](tasks.md) | `spec/changes/<id>/tasks.md` | 1+ | Tareas trazadas |
| [`log.md`](log.md) | `spec/changes/<id>/log.md` | 1+ | Decisiones, deuda y cierre |
| [`evidence.md`](evidence.md) | `spec/changes/<id>/evidence.md` | 2+ | Candidato, matriz de aceptación, revisión, riesgo observado y unificación |
| [`adr.md`](adr.md) | `spec/decisions/NNNN-slug.md` | 2+ | Decisión de arquitectura inmutable |
| [`postmortem.md`](postmortem.md) | `spec/archive/YYYYMMDD-hotfix-slug/postmortem.md` | Hotfix | Reconciliación en 24–48 h |
| [`agents.md`](agents.md) | `AGENTS.md` (raíz) | Todos | Protocolo para agentes |
| [`comunicacion.md`](comunicacion.md) | Referencia | Todos | Formatos de escalado y handoff |

## Cómo usarías las plantillas

1. Copia `constitution.md`, `project.md`, `state.md` y `agents.md`.
2. Crea una carpeta por dominio y copia `spec-viva.md` como
   `spec/specs/<dominio>/spec.md`.
3. Para cada cambio Nivel 1+, crea `spec/changes/<id>/` y copia `proposal.md`,
   `tasks.md` y `log.md`.
4. Para Nivel 2+, añade `design.md`, los deltas con `delta-spec.md` y
   `evidence.md`.
5. Al cerrar, completa la evidencia, fusiona los deltas en la spec viva y archiva
   el cambio.

También puedes usar el inicializador:

```powershell
.\scripts\init-rsdd.ps1 -Target C:\ruta\a\tu-proyecto -Profile standard
```

```bash
./scripts/init-rsdd.sh /ruta/a/tu-proyecto standard
```

## Reglas

- Las plantillas son la forma canónica de los artefactos.
- `evidence.md` es obligatorio en Nivel 2+ y recomendado en Nivel 1.
- No añadas secciones obligatorias sin actualizar la spec normativa.
- Mantén las plantillas en Markdown puro: sin dependencias, sin HTML complejo.
- Si una plantilla y una spec normativa se contradicen, manda la spec; es un bug
  que hay que corregir.
