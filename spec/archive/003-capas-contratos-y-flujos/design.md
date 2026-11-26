# DESIGN — [003-capas-contratos-y-flujos] Capas opcionales, contratos y flujos conversacionales

## 1. Enfoque técnico elegido

Extender R-SDD de forma compatible (`MINOR` `0.3.0`) mediante una **matriz de
capacidades** sobre `Core`:

- `Core ← Delivery` (`packs/delivery/`, Markdown puro sin tooling).
- `Core ← Toolkit` (`packs/toolkit/prompts/`, flujos conversacionales agnósticos).
- `Core ← Runtime` (`contracts/runtime-conformance.md`, contrato de entrada,
  invariantes y salida verificable).

`Core` nunca referencia `packs/` ni un runtime concreto como requisito
obligatorio. Desactivar cualquier pack deja el repositorio 100% utilizable.

## 2. Alternativas descartadas

- **Escalera obligatoria (`Core ← Toolkit ← Delivery`)**: obligaría a usar CLI
  para aplicar Nivel 3 en Markdown. Descartada.
- **Repositorios separados desde `v0.3.0`**: multiplicaría mantenimiento y deriva
  de versiones antes de validar en proyectos reales. Descartada.
- **Dependencias externas para validar enlaces Markdown**: violaría `ADR-0004`.
  Descartada; se implementa con expresiones regulares y `pathlib` estándar.

## 3. Puertos, adaptadores y contratos

- Nuevo contrato público: `contracts/runtime-conformance.md` (v0.3).
- Nuevo flag CLI opcional en `scripts/rsdd_check.py`: `--check-links`.
- Algoritmo `--check-links`:
  1. Recorre `.md` bajo `--root` ignorando `.git`, `.venv`, `venv`,
     `node_modules`, `__pycache__`.
  2. Elimina bloques cercados (```` ```...``` ````) y código en línea (`` `...` ``).
  3. Extrae enlaces Markdown `[texto](destino)` ignorando URLs externas
     (`http://`, `https://`, `mailto:`, `file://`), anclas (`#...`) y
     placeholders con `<`, `>`, `[` o `]`.
  4. Resuelve la ruta relativa (sin fragmento `#`) y comprueba que existe.

## 4. Modelo de datos, migraciones e idempotencia

- Compatible hacia atrás con todos los proyectos `v0.2.x`: `--check-links` es
  opt-in en la CLI (y activado en el CI propio del repo).

## 5. Seguridad, privacidad y observabilidad

- `contracts/runtime-conformance.md` prohíbe secretos en salidas/evidencia.
- Cero llamadas de red en `--check-links` (solo rutas locales).

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: falsos positivos de `--check-links` en plantillas con corchetes.
  Mitigación: ignorar bloques de código y placeholders con `<`, `>`, `[`, `]`, y
  cubrirlo con `unittest`.
- Plan de rollback: revertir cambios en `packs/`, `contracts/` y `--check-links`.
- ADRs asociadas: `/spec/decisions/0007-arquitectura-de-capas-y-packs-opcionales.md`.
