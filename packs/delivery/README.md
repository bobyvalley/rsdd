# Pack R-SDD Delivery (opcional)

Pack opcional de producto y arquitectura en **Markdown puro** para proyectos
**Nivel 3** (productos nuevos, varios dominios o varias fases).

- **Dependencia**: requiere únicamente `R-SDD Core` (`>= 0.3.0`). **No** requiere
  `Toolkit` ni ninguna CLI.
- **Degradación limpia**: si retiras este pack, tu `/spec` sigue siendo 100%
  válido para `Core`.
- **Fuera de alcance**: ejecución de agentes, colas, sandboxes o gestión de
  prompts runtime.

## Frontera con `Core` Nivel 3

`Core` establece la regla normativa de que Nivel 3 exige `brief/PRD`,
`arquitectura` y `ROADMAP.md` troceados en cambios Nivel 1–2. Este pack aporta
las plantillas concretas y el flujo operativo para hacerlo sin burocratizar.

## Contenido

| Artefacto | Destino en `/spec` | Propósito |
|---|---|---|
| [`templates/brief.md`](templates/brief.md) | `spec/product/brief.md` | Problema, usuarios, `OUT-nn` y criterio de paso |
| [`templates/prd.md`](templates/prd.md) | `spec/product/prd.md` | Épicas, requisitos funcionales, RNF y alcance |
| [`templates/architecture.md`](templates/architecture.md) | `spec/architecture/vision.md` | Contexto, dominios, puertos y ADRs |
| [`templates/epic.md`](templates/epic.md) | `spec/product/epics/<id>.md` | Descomposición en cambios Nivel 1–2 |
| [`workflows/discovery-a-cambios.md`](workflows/discovery-a-cambios.md) | Guía de flujo | Paso a paso desde la idea hasta `spec/changes/` |

## Regla de oro

Un cambio Nivel 3 **nunca** se implementa de golpe. `Delivery` existe para
convertir objetivos medibles (`OUT-nn`) en cambios atómicos Nivel 1–2.
