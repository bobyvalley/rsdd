# ADR-0005: Expediente de evidencia como artefacto separado

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

En `v0.1.0`, `log.md` mezclaba narrativa de ejecución con pruebas de cierre.
Al introducir en `v0.2.0` el candidato congelado, la matriz criterio →
verificación → evidencia, los hallazgos trazables y el riesgo observado, añadir
un artefacto obligatorio en Nivel 2+ requiere una ADR según la gobernanza de
R-SDD (`docs/10-gobernanza.md`).

## 2. Decisión

- `evidence.md` es un artefacto separado de `log.md` y obligatorio en Nivel 2+
  antes de la revisión independiente y el cierre.
- `log.md` conserva la narrativa cronológica (decisiones menores, supuestos,
  deuda y desviaciones); `evidence.md` recoge la prueba verificable del cierre.
- El candidato congelado acepta referencias inmutables o reproducibles en Git
  (commit o hash del diff) sin exigir firma criptográfica obligatoria.

## 3. Alternativas consideradas

- **Ampliar `log.md`**: mezcla narrativa con estructura verificable y dificulta
  la validación automática.
- **Formato JSON o binario**: rompe el principio de Markdown puro (`ADR-0004`).
- **Firma criptográfica obligatoria**: fricción excesiva en proyectos pequeños.

## 4. Consecuencias

- Positivas: separación clara entre relato y prueba; validación estructural
  sencilla en `rsdd_check.py`.
- Negativas: un archivo adicional en cambios Nivel 2+.
- Mitigación: plantilla de una página y exigencia solo antes de revisión/cierre
  (no bloquea `DRAFT` ni `CLARIFYING`).
