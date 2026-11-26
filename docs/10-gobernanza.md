# 10 — Gobernanza de R-SDD

Este documento explica cómo evoluciona la metodología sin romper a quienes ya la
usan.

## 1. Jerarquía normativa

```text
/spec/specs/*/spec.md       Requisitos normativos del método (qué debe cumplirse)
/spec/CONSTITUTION.md       Reglas del repositorio que define R-SDD
/templates/*                Forma canónica de los artefactos
/docs/*                     Explicación (informativo)
/examples/*                 Aplicación demostrativa
/scripts/*                  Herramientas de apoyo
```

Si hay contradicción:

1. Manda `/spec`.
2. Después, las plantillas.
3. Después, el manual.
4. Después, los ejemplos.

Una contradicción es un bug de la metodología y debe corregirse en el mismo
cambio.

## 2. Versionado

R-SDD usa **SemVer** (`MAJOR.MINOR.PATCH`).

| Tipo | Cuándo | Ejemplo |
|---|---|---|
| **MAJOR** | Cambio incompatible en artefactos, estados, niveles o protocolo de agentes | Eliminar `log.md`; cambiar el significado de un nivel |
| **MINOR** | Nueva capacidad compatible | Nuevo artefacto opcional; nueva puerta; nuevo perfil de inicialización |
| **PATCH** | Aclaración, corrección o ejemplo | Corregir una errata; aclarar un escenario |

Reglas:

- `VERSION` contiene la versión vigente.
- `CHANGELOG.md` registra cada versión.
- Un MAJOR requiere ADR y guía de migración.
- Un MINOR no rompe artefactos existentes.
- Un PATCH no cambia comportamiento del método.

## 3. Proceso de cambio

Todo cambio de método sigue R-SDD:

1. **Propuesta**: `spec/changes/NNN-slug/proposal.md` con clasificación A–E.
2. **Aclaración**: preguntas abiertas a cero.
3. **Diseño** (Nivel 2+): `design.md`, deltas en `spec/specs/` y ADR si aplica.
4. **Planificación**: `tasks.md` con trazabilidad.
5. **Aprobación humana** antes de modificar la spec normativa.
6. **Ejecución**: actualizar spec, docs, plantillas, ejemplo, scripts y checks.
7. **Verificación**: `rsdd_check.py`, revisión independiente, coherencia.
8. **Cierre**: fusionar deltas, archivar, actualizar `STATE.md` y `CHANGELOG.md`.

## 4. RFC para cambios grandes

Un cambio MAJOR o una decisión de método con impacto amplio debe abrir un
**RFC** (issue con la plantilla de propuesta metodológica) antes de implementar.

Un RFC incluye:

- Problema y motivación.
- Alternativas consideradas.
- Impacto en artefactos, plantillas, scripts y usuarios.
- Plan de migración.
- Compatibilidad hacia atrás.
- Decisión y fecha.

## 5. ADRs

- Una decisión relevante = una ADR.
- Las ADRs son inmutables: no se editan; se sustituyen por otra.
- Formato: contexto, decisión, alternativas, consecuencias.
- Ubicación: `spec/decisions/NNNN-slug.md`.
- Estados: `PROPOSED`, `ACCEPTED`, `SUPERSEDED`.

Decisiones que probablemente merecen ADR:

- Cambiar el modelo de niveles o ejes.
- Cambiar estados de tarea o su semántica.
- Añadir o eliminar un artefacto obligatorio.
- Cambiar la política de contexto o de permisos de agentes.
- Adoptar una herramienta o dependencia.
- Cambiar el idioma canónico.

## 6. Compatibilidad y deprecación

- Un artefacto no se elimina en un MINOR. Primero se marca **deprecated** y se
  documenta la alternativa.
- La eliminación efectiva ocurre en el siguiente MAJOR.
- Las plantillas antiguas siguen funcionando durante al menos un MINOR.
- Los scripts aceptan la estructura antigua mientras sea razonable, o muestran
  un error claro con instrucciones de migración.

## 7. Traducciones

- El español es el idioma canónico.
- Las traducciones son bienvenidas y viven en `docs/<lang>/` cuando existan.
- Una traducción no sustituye la versión canónica sin una ADR.
- Si una traducción contradice la canónica, manda la canónica.

## 8. Roles de gobernanza

| Rol | Responsabilidad |
|---|---|
| **Maintainer** | Revisa y aprueba cambios de método; cuida la coherencia global |
| **Owner de dominio** | Custodia una spec normativa (metodología, artefactos, agentes, verificación) |
| **Contribuidor** | Propone cambios, redacta artefactos, ejecuta puertas |
| **Revisor independiente** | Audita contra spec y constitución |

En proyectos pequeños, una persona puede asumir varios roles, pero no debe
aprobar sola un cambio MAJOR sin revisión.

## 9. Puertas de calidad del repositorio

Antes de cerrar cualquier cambio de método:

```bash
python scripts/rsdd_check.py --spec-dir spec --strict
python scripts/rsdd_check.py --spec-dir examples/minimal/spec
```

Además:

- [ ] Docs y plantillas coherentes con la spec.
- [ ] Ejemplo actualizado si cambia un formato.
- [ ] `CHANGELOG.md` actualizado.
- [ ] `VERSION` actualizado si hay release.
- [ ] Sin enlaces rotos.
- [ ] Sin secretos ni datos reales.

## 10. Release checklist

- [ ] Cambios aprobados y archivados.
- [ ] `VERSION` actualizado.
- [ ] `CHANGELOG.md` con fecha y resumen.
- [ ] `rsdd_check.py` en verde para spec y ejemplo.
- [ ] Scripts de inicialización probados en un directorio temporal.
- [ ] Etiqueta Git (`vX.Y.Z`) cuando se pida publicar.
- [ ] Notas de migración si es MAJOR.

## 11. Principio de gobernanza

**La metodología se predica con el ejemplo.** Si R-SDD exige trazabilidad,
propuestas y cierre, sus propios cambios deben tenerlos. Si no, pierde
autoridad.
