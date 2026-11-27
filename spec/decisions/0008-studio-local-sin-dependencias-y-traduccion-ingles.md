# ADR-0008: Studio local sin dependencias y traducción al inglés consolidada

Fecha: 2026-11-27

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

Para completar la Fase 4 (`v0.5.0`) de `spec/ROADMAP.md`, R-SDD necesita:

1. Una interfaz visual local (`packs/studio/`) que permita a perfiles técnicos y
   no técnicos explorar `/spec`, clasificar riesgo A–E, redactar cambios y
   verificar el cierre sin fricción.
2. Documentación en inglés (`P02` en `STATE.md`) sin duplicar el mantenimiento de
   14 documentos normativos/informativos.

## 2. Decisión

- **`packs/studio/` sin dependencias externas ni base de datos**: servidor local
  en Python 3 estándar (`http.server` en `127.0.0.1`) y frontend en HTML/CSS/JS
  vanilla que lee y escribe directamente `/spec` en disco, preservando
  `spec/archive/` en solo lectura (`403`) y delegando validación y `close-check`
  en `scripts/rsdd_check.py` y `packs/toolkit/cli/rsdd.py`.
- **Traducción consolidada al inglés**: `README.en.md` en la raíz + 4 guías
  temáticas en `docs/en/`, declarando explícitamente que el español (`/spec`)
  sigue siendo la fuente normativa canónica (`ADR-0002`).

## 3. Alternativas consideradas

- **Frontend con Node/React/Vite**: introduciría `package.json`, compilación y
  mantenimiento de dependencias en el repositorio. Descartada (`ADR-0004`).
- **Traducir los 14 archivos de `docs/` uno a uno**: alto riesgo de deriva
  documental en cada versión `0.x`. Descartada en favor de 4 guías
  consolidadas.

## 4. Consecuencias

- Positivas: cero dependencias en todo el repo, arranque instantáneo con
  Python 3, degradación limpia al retirar `packs/studio/` y menor coste de
  mantenimiento en inglés.
- Negativas: interfaz sobria sin componentes complejos de UI.
- Impacto en CONSTITUTION.md o contratos: ninguno; refuerza `ADR-0002` y
  `ADR-0004`.
