# ADR-0009: Manifiesto ejecutable y motor determinista de deltas

Fecha: 2026-11-27

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

Motores externos de ejecución (`Runtime-Compliant`) necesitan consumir las
reglas de `CONSTITUTION.md`, los escenarios de deltas y el grafo de tareas de
`tasks.md` de forma determinista, así como generar `evidence.md`, fusionar
deltas en el Paso 9 y certificar conformidad sin reimplementar parsers de
Markdown en cada runtime.

## 2. Decisión

- **Markdown sigue siendo la única fuente de verdad** (`/spec`).
- Añadir en `packs/toolkit/cli/rsdd_engine.py` (Python 3 estándar, cero
  dependencias) un compilador de solo lectura `change export` hacia JSON
  (`contracts/change-manifest.v1.md`), fusión automática de Paso 9
  (`change archive`), generador `evidence build` desde resultados reales y
  verificador `conformance`.
- Endurecer `scripts/rsdd_check.py` para validar consistencia de deltas activos
  contra specs vivas y detectar ciclos en `Dependencias:` de `tasks.md`.

## 3. Alternativas consideradas

- **Migrar `/spec` a YAML/JSON nativo**: empeora la legibilidad humana y rompe
  `ADR-0004`. Descartada.
- **Que cada runtime parsee Markdown por su cuenta**: duplica lógica y provoca
  divergencias de interpretación. Descartada.

## 4. Consecuencias

- Positivas: cualquier runtime externo puede operar sobre R-SDD por contrato
  estable sin acoplar `Core`; automatiza el Paso 9 evitando specs desactualizadas.
- Negativas: exige mantener compatibilidad de `change-manifest.v1.md`.
- Impacto en CONSTITUTION.md o contratos: añade `contracts/change-manifest.v1.md`
  y requisito `VER-R11` en `spec/specs/verificacion/spec.md`.
