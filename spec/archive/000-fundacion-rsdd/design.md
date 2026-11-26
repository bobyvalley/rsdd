# DESIGN — 000-fundacion-rsdd Fundación de R-SDD

## 1. Enfoque técnico elegido

Repositorio documental con separación estricta de capas:

- `/spec` — especificación normativa del método (dogfooding).
- `/docs` — manual explicativo.
- `/templates` — kit canónico de artefactos.
- `/examples/minimal` — aplicación completa de referencia.
- `/scripts` — inicializadores y validador sin dependencias.
- `/.github` — plantillas de contribución y CI.

La fuente de verdad es `/spec`. El manual explica; las plantillas
operacionalizan; el ejemplo demuestra; el validador comprueba.

## 2. Alternativas descartadas

- **Un único README gigante**: simple, pero sin normativa, sin ejemplo y sin
  verificación. Se descarta por incoherencia a medio plazo.
- **Solo `/docs`**: buena explicación, pero sin contrato normativo. Se descarta
  porque docs y specs divergen.
- **CLI obligatoria desde el día uno**: mejor experiencia, pero lock-in y coste
  de mantenimiento. Se pospone (ADR-0004).
- **Empezar con traducción al inglés**: duplica el mantenimiento antes de
  validar el método. Se pospone (ADR-0002).

## 3. Puertos, adaptadores y contratos

No aplica arquitectura de software ejecutable. Los "contratos" son:

- Formato de artefactos (`templates/` y specs de `artefactos`).
- Estructura de `/spec` (`ART-R01`).
- Protocolo de agentes (`AGT-R01`–`AGT-R06`).
- Interfaz del validador (`scripts/rsdd_check.py --spec-dir`).

## 4. Modelo de datos, migraciones e idempotencia

- No hay base de datos ni migraciones.
- Los scripts son idempotentes: no sobrescriben archivos existentes salvo
  `-Force`.
- El validador es de solo lectura.

## 5. Seguridad, privacidad y observabilidad

- Sin secretos ni datos personales reales.
- Los ejemplos usan datos ficticios.
- El validador no envía información a la red.
- La CI solo ejecuta comprobaciones locales.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- **Riesgo**: sobredocumentación y baja adopción.
  - Mitigación: niveles, perfil `minimal`, guías de adopción y ejemplos.
- **Riesgo**: deriva entre spec, docs y plantillas.
  - Mitigación: constitución, validador y checklist de cierre.
- **Riesgo**: complejidad del validador.
  - Mitigación: comprobaciones estructurales, sin dependencias, ampliables.
- **Rollback**: al ser un repositorio nuevo, se puede revertir el commit
  fundacional sin pérdida de datos. Si ya hubiera adopciones, se aplicaría
  SemVer y una guía de migración.

## 7. ADRs asociadas

- ADR-0001: usar R-SDD para desarrollar R-SDD.
- ADR-0002: español como idioma canónico.
- ADR-0003: versionado SemVer y spec normativa en `/spec`.
- ADR-0004: Markdown puro y scripts sin dependencias.
