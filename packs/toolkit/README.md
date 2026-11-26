# Pack R-SDD Toolkit (opcional)

Pack opcional orientado a reducir la fricción al redactar y verificar
artefactos R-SDD sin acoplar `Core` a ninguna herramienta.

- **Dependencia**: requiere únicamente `R-SDD Core` (`>= 0.3.0`).
- **Degradación limpia**: si dejas de usar `Toolkit`, todos los archivos de
  `/spec` siguen siendo Markdown puro 100% editables a mano.

## Qué incluye en `v0.3.0`

Flujos conversacionales agnósticos (`prompts/`) para cualquier agente o IDE de
IA, pensados para sustituir el síndrome de la página en blanco por entrevistas
fluidas paso a paso:

| Flujo | Cuándo usarlo | Qué genera o completa |
|---|---|---|
| [`prompts/entrevista-proyecto.md`](prompts/entrevista-proyecto.md) | Al arrancar un proyecto nuevo o brownfield | `spec/PROJECT.md`, `spec/CONSTITUTION.md` y `spec/STATE.md` |
| [`prompts/entrevista-cambio.md`](prompts/entrevista-cambio.md) | Al iniciar cualquier petición o cambio | Clasificación A–E, `proposal.md`, `design.md`, deltas y `tasks.md` |
| [`prompts/asistente-cierre.md`](prompts/asistente-cierre.md) | En Pasos 8 y 9 antes de archivar | `evidence.md`, riesgo observado, fusión y `STATE.md` |
| [`prompts/entrevista-delivery.md`](prompts/entrevista-delivery.md) | Solo en Nivel 3 si usas `packs/delivery/` | `brief.md`, `prd.md`, `vision.md` y troceado en cambios Nivel 1–2 |

## Hoja de ruta de `Toolkit`

- `v0.4.0`: CLI interactiva ligera (`rsdd init / new / check / close-check`) en
  biblioteca estándar de Python y GitHub Action reutilizable.
