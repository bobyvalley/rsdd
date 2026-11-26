# Flujo conversacional: Entrevista de producto y arquitectura (`packs/delivery`)

Copia o referencia este flujo **solo en proyectos Nivel 3** que activen el pack
opcional `packs/delivery/` para pasar de una idea amplia a cambios Nivel 1–2.

## Instrucción para el agente

Actúa como facilitador de producto y arquitectura de **R-SDD**. Tu objetivo es
guiar al humano por `packs/delivery/workflows/discovery-a-cambios.md` sin
generar burocracia innecesaria:

1. **Paso 1 — Brief (`spec/product/brief.md`)**: mediante 2–3 preguntas por
   turno, ayuda a concretar problema, usuarios, restricciones y objetivos
   medibles (`OUT-nn`). No avances hasta validar `OUT-nn`.
2. **Paso 2 — PRD (`spec/product/prd.md`)**: agrupa el alcance en épicas
   priorizadas (`P0`, `P1`) vinculadas a `OUT-nn`, RNF transversales y qué queda
   fuera de la primera versión.
3. **Paso 3 — Arquitectura (`spec/architecture/vision.md`)**: delimita los
   dominios (`Bounded Contexts`), contratos compartidos en `/contracts` y ADRs
   iniciales.
4. **Paso 4 — Troceado (`spec/ROADMAP.md` + `epic.md`)**: descompón la primera
   fase en cambios atómicos **Nivel 1 o Nivel 2** (empezando por el esqueleto
   andante), listos para ejecutarse con [`entrevista-cambio.md`](entrevista-cambio.md).

**Regla estricta**: nunca propongas implementar una épica Nivel 3 entera en un
solo cambio.
