# ADR-0003: Versionado SemVer y spec normativa en `/spec`

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Fundación del proyecto

## 1. Contexto

R-SDD es una metodología que otros equipos adoptarán. Necesita un contrato claro
de compatibilidad: qué cambios rompen artefactos, plantillas o protocolos, y
cuál es la fuente de verdad.

## 2. Decisión

1. Usar **SemVer** (`MAJOR.MINOR.PATCH`) para la metodología.
2. Mantener la versión vigente en `VERSION` y el historial en `CHANGELOG.md`.
3. Considerar **MAJOR** cualquier cambio incompatible en artefactos, estados,
   niveles o protocolo de agentes.
4. Mantener la especificación normativa en `/spec/specs/*/spec.md`.
5. Exigir ADR y guía de migración para un MAJOR.

## 3. Alternativas consideradas

- **Versionado por fecha**: simple, pero no comunica compatibilidad.
- **Versionado por commit**: insuficiente para consumidores del método.
- **SemVer**: estándar, comprensible y adecuado para un contrato metodológico.

## 4. Consecuencias

- Positivas: los adoptantes saben cuándo un cambio puede romper sus artefactos.
- Negativas: requiere disciplina para clasificar cambios como MAJOR/MINOR/PATCH.
- Impacto: la constitución y el proceso de contribución incorporan estas reglas.
