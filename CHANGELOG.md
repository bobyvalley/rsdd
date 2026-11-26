# Changelog

Todos los cambios relevantes de R-SDD se documentan aquí. El formato sigue
[Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el versionado usa
[SemVer](https://semver.org/lang/es/).

## [Unreleased]

### Añadido

- Nada todavía.

## [0.2.0] — 2026-11-26

### Añadido

- Expediente de evidencia `evidence.md` obligatorio en Nivel 2+.
- Candidato congelado y matriz de aceptación criterio → verificación → evidencia.
- Riesgo observado y reescalado al cerrar; el nivel nunca baja.
- Hallazgos de revisión con ID, evidencia y disposición.
- Registro de supuestos del agente con riesgo y evidencia.
- Sincronización declarada en specs vivas y `STATE.md`.
- Nuevo manual `docs/12-evidencia-ejecutable.md`.
- Validación estructural ampliada en `scripts/rsdd_check.py`.
- Ejemplo mínimo actualizado con evidencia y riesgo observado.

## [0.1.0] — 2026-11-26

### Añadido

- Fundación de R-SDD como metodología y especificación normativa.
- Modelo de artefactos: `CONSTITUTION.md`, `PROJECT.md`, `STATE.md`,
  `GLOSSARY.md`, specs vivas, cambios con deltas, ADRs y archivo.
- Escalado por riesgo con cinco ejes (A–E), regla de override y reescalado en
  caliente.
- Ciclo de nueve pasos con criterios de salida.
- Verificación en tres capas y puertas deterministas.
- Protocolo de agentes: estados, autonomía, roles, permisos y formatos de
  escalado/handoff.
- Kit de plantillas copiables.
- Ejemplo mínimo completo con un cambio cerrado.
- Scripts de inicialización para PowerShell y bash.
- Validador determinista `scripts/rsdd_check.py` y workflow de CI.
- ADRs de fundación, dogfooding y versionado.

### Notas

- La licencia está pendiente de decisión.
- La traducción al inglés se planifica para una versión futura.
