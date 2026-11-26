# CONSTITUTION — R-SDD

Última actualización: 2026-11-26 | ADR vigente: ADR-0001

Reglas del repositorio que define y evoluciona R-SDD. Este repositorio se aplica
R-SDD a sí mismo.

## 1. Arquitectura documental

### OBLIGATORIO (bloquea merge)

- **Una sola fuente normativa**: `/spec/specs/*/spec.md` define qué es R-SDD. Si
  `/docs`, `/templates` o `/examples` contradicen `/spec`, manda `/spec` y la
  contradicción se corrige en el mismo cambio.
- **Separación normativo/informativo**: `/spec` norma, `/docs` explica,
  `/templates` operacionaliza, `/examples` demuestra. No se mezclan.
- **Presente vs. futuro**: las specs vivas describen R-SDD tal como es. Los
  cambios en `spec/changes/` describen cómo será. Al cerrar, los deltas se
  fusionan.
- **Markdown puro**: todos los artefactos deben ser legibles y editables sin
  herramientas propietarias.
- **Agnosticismo**: R-SDD no puede depender de una CLI, un proveedor de IA, un
  gestor de tareas ni un servicio concreto para ser aplicable.
- **Plantillas canónicas**: `templates/` es la forma oficial de los artefactos.
  Un cambio de formato obligatorio exige actualizar plantilla, spec, docs y
  ejemplo.
- **Scripts con biblioteca estándar**: `scripts/rsdd_check.py` y los
  inicializadores no pueden añadir dependencias externas sin ADR.

### RECOMENDADO

- Archivos pequeños y con una responsabilidad clara.
- Una idea por párrafo; tablas para comparativas.
- Enlaces relativos entre documentos.
- Ejemplos concretos siempre que se introduzca un concepto nuevo.

## 2. Idioma y estilo

### OBLIGATORIO

- El español es el idioma canónico (ADR-0002).
- Terminología consistente con `spec/GLOSSARY.md`.
- Los IDs de requisito (`MET-R01`, `ART-R01`, `AGT-R01`, `VER-R01`) son estables
  y no se reutilizan.
- Los ejemplos no contienen secretos, credenciales ni datos personales reales.

### RECOMENDADO

- Frases cortas, voz activa, sin jerga innecesaria.
- Traducciones al inglés en `docs/en/` cuando existan; nunca sustituyen la
  canónica sin ADR.

## 3. Calidad y puertas deterministas (Capa 1)

### OBLIGATORIO

- Antes de cerrar un cambio de método:

  ```bash
  python scripts/rsdd_check.py --spec-dir spec --strict
  python scripts/rsdd_check.py --spec-dir examples/minimal/spec
  ```

- Coherencia entre spec, docs, plantillas, ejemplo y scripts.
- Nivel 2+ exige `evidence.md` con candidato congelado, matriz de aceptación,
  hallazgos y riesgo observado.
- `CHANGELOG.md` actualizado si cambia el comportamiento del método.
- `VERSION` actualizado en cada release.
- Sin enlaces relativos rotos en los documentos modificados.
- Sin secretos ni datos reales.

### RECOMENDADO

- Probar los inicializadores en un directorio temporal antes de cerrar.
- Revisión independiente de los cambios Nivel 2+.

## 4. Versionado y cambios

### OBLIGATORIO

- SemVer (`MAJOR.MINOR.PATCH`) según ADR-0003.
- Todo cambio Nivel 1+ vive en `spec/changes/<id>/` con propuesta, tareas y log.
- Nivel 2+ exige `design.md`, deltas y aprobación humana antes de modificar la
  spec normativa.
- Las ADRs son inmutables; se sustituyen, no se editan.
- Un cambio MAJOR requiere guía de migración.

## 5. Autonomía de agentes

### OBLIGATORIO

- Los agentes leen `CONSTITUTION.md`, `STATE.md` y solo las specs afectadas.
- Los agentes no modifican `spec/specs/` ni el validador para hacer pasar una
  comprobación.
- Los agentes reportan `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` o
  `BLOCKED`.
- Los agentes no hacen commit, push ni PR salvo petición explícita.

## 6. Definición de Done global

- [ ] Requisitos y escenarios actualizados en la spec normativa.
- [ ] Docs, plantillas y ejemplo coherentes.
- [ ] `rsdd_check.py` en verde para `spec` y `examples/minimal/spec`.
- [ ] `evidence.md` completo en Nivel 2+ (candidato, matriz, hallazgos y riesgo observado).
- [ ] Spec viva y `STATE.md` con sincronización declarada.
- [ ] `CHANGELOG.md` y `VERSION` actualizados si aplica.
- [ ] Cambio fusionado y archivado; `STATE.md` actualizado.
- [ ] Sin secretos, datos reales ni enlaces rotos.

## 7. Estado actual vs. objetivo

R-SDD nace como proyecto nuevo; no hay deuda brownfield que gobernar. Las reglas
de esta constitución aplican desde la versión `0.1.0`.

## 8. Reglas de conflicto

Si dos reglas chocan:

1. Prioridad a no inventar ni falsear verificaciones.
2. Prioridad a la fuente normativa (`/spec`).
3. Prioridad a la proporcionalidad al riesgo.
4. Si el conflicto persiste, detente y escala a un humano.
