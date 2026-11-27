# 13 — Capas, packs opcionales y conformidad

R-SDD está diseñado como una **matriz de capacidades**, no como una escalera
obligatoria. Todo proyecto parte de **`Core`** (100% Markdown + Git) y activa
únicamente las capas que reducen fricción real.

```mermaid
flowchart TD
  CORE["R-SDD Core (Obligatorio)<br/>Specs vivas, niveles A–E, 9 pasos, deltas, evidence.md"]
  DEL["Pack Delivery (Opcional)<br/>Brief, PRD por outcomes, arquitectura, épicas"]
  TOOL["Pack Toolkit (Opcional)<br/>Flujos conversacionales, CLI ligera y GitHub Action"]
  RUN["Runtime externo (Opcional)<br/>Motor de agentes conforme por contrato"]

  DEL -->|"depende de"| CORE
  TOOL -->|"depende de"| CORE
  RUN -->|"conforme a contratos de"| CORE
```

## 1. Combinaciones válidas

| Combinación | Cuándo usarla | Herramientas requeridas |
|---|---|---|
| **`Core` solo** | Prototipos, apps pequeñas, servicios o equipos que solo quieren Markdown + Git | Ninguna |
| **`Core + Delivery`** | Productos Nivel 3 con varias fases y equipos de producto/arquitectura | Ninguna (Markdown puro) |
| **`Core + Toolkit`** | Equipos humano-IA que quieren entrevistas conversacionales fluidas para redactar specs | Agente/IDE de IA (opcional) |
| **`Core + Delivery + Toolkit`** | Productos grandes con entrevistas guiadas desde el brief hasta el cierre | Agente/IDE de IA (opcional) |
| **`Core + Runtime externo`** | Ejecución automatizada por un motor externo conforme | Motor externo `Runtime-Compliant` |

## 2. Reglas de aislamiento y degradación limpia

1. **`Core` no conoce packs ni runtimes**: la especificación normativa en
   `/spec` funciona igual si eliminas `/packs`.
2. **`Delivery` no depende de `Toolkit`**: nunca necesitas una CLI para hacer
   brief, PRD o arquitectura en R-SDD.
3. **Degradación limpia**: si un equipo deja de usar `Toolkit` o `Delivery`, sus
   artefactos en `/spec` siguen siendo Markdown puro 100% válidos.
4. **Identidad propia**: todos los packs, plantillas y flujos de R-SDD son
   originales del método; no dependen de marcas ni formatos de terceros.

## 3. Contratos y conformidad

- **Core-Compliant**: cumple la estructura `/spec`, clasificación A–E, deltas,
  `evidence.md` en Nivel 2+ y sincronización (`rsdd_check.py --strict`).
- **Runtime-Compliant**: cualquier motor externo que respete las entradas,
  invariantes y salidas definidas en
  [`contracts/runtime-conformance.md`](../contracts/runtime-conformance.md).

## 4. Visión futura (fuera de `v0.4.0`)

- `v0.5.0`: `packs/studio/` (UI local opcional *local-first* sobre `/spec`),
  traducción al inglés (`docs/en/`) y guía multi-repositorio.
- `v1.0.0`: estabilización de `Core` y suite `Runtime Conformance`.

Referencias: [`packs/delivery/README.md`](../packs/delivery/README.md) y
[`packs/toolkit/README.md`](../packs/toolkit/README.md).
