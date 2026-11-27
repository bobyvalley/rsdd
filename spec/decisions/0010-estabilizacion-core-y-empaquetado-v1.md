# ADR-0010: Estabilización Core 1.0.0, empaquetado sin dependencias y conformidad ejecutable

Fecha: 2026-11-28

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

Tras validar R-SDD en proyecto real (Fase 2: tres cambios completos cerrados
con `evidence.md` y `RUNTIME-COMPLIANT` en Speklay y su piloto), el núcleo
normativo (`Core`), los contratos públicos (`runtime-conformance.md` y
`change-manifest.v1.md`) y el motor determinista del Toolkit han demostrado
estabilidad suficiente para alcanzar `v1.0.0` (`ADR-0003`).

## 2. Decisión

1. **Congelar `R-SDD Core 1.0.0`**: mantener compatibilidad hacia atrás con los
   artefactos `0.6.x` durante toda la rama `1.x`.
2. **Congelar contratos públicos**: `contracts/runtime-conformance.md` en
   `1.0.0` y `contracts/change-manifest.v1.md` en `1.3.0`, respaldados por una
   suite ejecutable de certificación en `contracts/conformance/`.
3. **Empaquetado estándar sin dependencias externas (`ADR-0004`)**: publicar
   `pyproject.toml` (`dependencies = []`, solo biblioteca estándar de Python 3)
   y el flag `rsdd --version`, preservando el uso directo de scripts y copias
   vendored.
4. **Publicar guías de adopción brownfield (`docs/14-adopcion-brownfield.md`) y
   migración `0.x → 1.0.0` (`docs/15-migracion-v1.md`)** de forma agnóstica y
   sin herramientas propietarias.

## 3. Alternativas consideradas

- **Mantener R-SDD en `0.x` indefinidamente**: dificulta la adopción estable
  por runtimes externos. Descartada.
- **Añadir dependencias externas en el empaquetado CLI**: viola `ADR-0004`.
  Descartada.

## 4. Consecuencias

- Positivas: estabilidad contractual `1.x`, instalación opcional vía `pip`/`pipx`
  con cero dependencias y certificación automática de conformidad en CI.
- Impacto: requiere guía de migración (`docs/15-migracion-v1.md`) y cierre
  formal de las Fases 2 y 5 en `spec/ROADMAP.md`.
