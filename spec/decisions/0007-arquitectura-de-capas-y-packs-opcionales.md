# ADR-0007: Arquitectura de capas y packs opcionales

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

R-SDD `v0.2.1` ofrece un núcleo sólido (`Core`) con evidencia ejecutable, pero
necesita crecer hacia tres necesidades reales sin perder su simplicidad ni
imponer herramientas obligatorias:

1. Plantillas y flujos ligeros de producto/arquitectura para Nivel 3 (`Delivery`).
2. Flujos conversacionales y futura automatización para evitar el síndrome de la
   página en blanco (`Toolkit` y futura UI local `Studio`).
3. Un contrato público para que motores externos de agentes (`Runtime`) puedan
   ejecutar cambios R-SDD con garantías verificables.

## 2. Decisión

- Adoptar una **matriz de capacidades** sobre `Core`, no una escalera
  obligatoria:
  - `Core ← Delivery` (`packs/delivery/`, Markdown puro, sin tooling).
  - `Core ← Toolkit` (`packs/toolkit/`, flujos conversacionales y futura CLI).
  - `Core ← Studio` (`packs/studio/` futuro, UI local *local-first* sobre `/spec`).
  - `Core ← Runtime` (`contracts/runtime-conformance.md`).
- `Core` nunca conoce ni exige ningún pack ni runtime; retirar un pack deja el
  repositorio 100% usable en Markdown y Git.
- Mantener un monorepo aislado por carpetas (`/packs/`) hasta `v1.0.0` para
  evitar deriva de versiones.
- Todos los packs, plantillas y flujos mantienen identidad 100% propia de R-SDD,
  sin copiar textos ni marcas de terceros.

## 3. Alternativas consideradas

- **Escalera obligatoria (`Core ← Toolkit ← Delivery`)**: obligaría a instalar
  CLI para usar Nivel 3 en Markdown. Descartada.
- **Repositorios separados desde `v0.3.0`**: multiplicaría mantenimiento y
  desalineación de versiones antes de validar en proyectos reales. Descartada.
- **Integrar runtime de agentes dentro de R-SDD**: acoplaría el método a un
  motor o proveedor de LLM, rompiendo el agnosticismo (`ADR-0004`). Descartada.

## 4. Consecuencias

- Positivas: `Core` permanece pequeño y estable; cualquier equipo adopta solo
  lo que necesita; los runtimes externos se integran por contrato verificable.
- Negativas: requiere disciplina de aislamiento para no filtrar dependencias de
  packs futuros hacia `Core`.
- Impacto en CONSTITUTION.md o contratos: añade `contracts/runtime-conformance.md`
  y extiende `metodologia/spec.md` (`MET-R09`) y `verificacion/spec.md` (`VER-R10`).
