# ADR-0001: Usar R-SDD para desarrollar R-SDD

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Fundación del proyecto

## 1. Contexto

R-SDD exige que los proyectos mantengan una especificación normativa, cambios
aislados, deltas, estado persistente y verificación en capas. Si el propio
repositorio de R-SDD no cumple esas reglas, el método pierde credibilidad y las
contradicciones entre docs y spec se vuelven inevitables.

## 2. Decisión

Aplicar R-SDD al desarrollo de R-SDD (*dogfooding*):

- `/spec` contiene la especificación normativa del método.
- `/docs` es explicativo.
- `/templates` es la forma canónica de los artefactos.
- Los cambios de método se tramitan en `spec/changes/` y se archivan en
  `spec/archive/`.
- El validador `scripts/rsdd_check.py` es una puerta determinista del propio
  repositorio.

## 3. Alternativas consideradas

- **Solo `/docs`**: más simple, pero sin fuente normativa ni verificación; las
  contradicciones serían inevitables.
- **Solo `/spec`**: normativo pero sin manual explicativo; difícil de adoptar.
- **Dogfooding completo**: más trabajo inicial, pero coherente y verificable.

## 4. Consecuencias

- Positivas: coherencia, credibilidad, ejemplos reales y detección temprana de
  fricciones del método.
- Negativas: cada cambio de método requiere actualizar varias capas y pasar el
  validador.
- Impacto en la constitución: se añade la regla de coherencia spec/docs/templates
  y la puerta `rsdd_check.py`.
