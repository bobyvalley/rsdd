# Contribuir a R-SDD

Gracias por querer mejorar R-SDD. Esta es una metodología **abierta**, creada
por **Roberto Lavalle** para que **todo el mundo pueda utilizarla** libremente.
Cualquier crítica, objeción o propuesta de mejora es bienvenida: cuestionar las
reglas con casos reales es la mejor forma de hacer evolucionar el método.

Este repositorio aplica su propio método: los cambios de método se tramitan como
cambios R-SDD en `spec/changes/`.

## Principios de contribución

1. **Una idea por cambio.** No mezcles una corrección de redacción con un cambio
   de niveles o de estados.
2. **Normativo primero.** Si cambias el comportamiento del método, actualiza la
   spec normativa en `/spec/specs/`, luego el manual, las plantillas y el
   validador.
3. **Coherencia total.** Un requisito no está terminado hasta que spec, docs,
   plantillas, ejemplo y checks dicen lo mismo.
4. **Sin dependencias innecesarias.** Los scripts usan la biblioteca estándar.
   Las plantillas son Markdown puro.
5. **Compatibilidad.** R-SDD es agnóstico de herramientas. Evita atarlo a un
   producto, una CLI o un proveedor de IA.

## Cómo proponer un cambio

1. Abre un issue con la plantilla **Propuesta metodológica** o crea directamente
   `spec/changes/NNN-slug/proposal.md` usando la plantilla.
2. Clasifica el riesgo con los ejes A–E y justifica la puntuación.
3. Aclara todas las preguntas abiertas antes de diseñar.
4. Si el cambio es Nivel 2+, añade `design.md` y los deltas de spec.
5. Añade `tasks.md` con tareas atómicas, requisito cubierto y verificación.
6. Ejecuta las puertas:

   ```bash
   python scripts/rsdd_check.py --spec-dir spec --strict
   python scripts/rsdd_check.py --spec-dir examples/minimal/spec
   ```

7. Cierra el cambio: completa `evidence.md`, fusiona deltas, actualiza las fechas
   de sincronización de las specs y `STATE.md`, mueve la carpeta a
   `spec/archive/` y actualiza `CHANGELOG.md` si procede.

## Convención de nombres

- Cambios: `NNN-slug-en-kebab-case` (por ejemplo, `002-traduccion-ingles`).
- ADRs: `NNNN-titulo-corto.md`, inmutables; para cambiarlas se crea otra ADR que
  las sustituya.
- Requisitos: `DOM-Rnn` (funcionales) y `DOM-NFnn` (no funcionales), con ID
  estable. Los IDs no se reutilizan.

## Estilo

- Markdown puro, UTF-8, una idea por párrafo, tablas para comparativas.
- Español claro y directo. Términos del glosario en `spec/GLOSSARY.md`.
- Sin emojis salvo que el cambio lo justifique.
- Enlaces relativos entre documentos.

## Versionado

R-SDD usa SemVer:

- **MAJOR**: cambios incompatibles en artefactos, estados, niveles o protocolo de
  agentes.
- **MINOR**: nuevos artefactos, comprobaciones o capacidades compatibles.
- **PATCH**: aclaraciones, correcciones y ejemplos.

Toda versión se registra en `VERSION` y `CHANGELOG.md`. Los cambios MAJOR
requieren una ADR y una guía de migración.

## Revisión

Un cambio de método debe pasar:

- [ ] Clasificación de riesgo documentada.
- [ ] Preguntas abiertas a cero.
- [ ] Spec normativa actualizada con escenarios verificables.
- [ ] Docs y plantillas coherentes.
- [ ] Ejemplo actualizado si cambia el formato.
- [ ] `evidence.md` completo en Nivel 2+ (matriz, hallazgos, riesgo observado).
- [ ] `python scripts/rsdd_check.py --spec-dir spec --strict` en verde.
- [ ] Revisión independiente contra spec, no contra preferencias.

## Commits

Se recomienda Conventional Commits:

```text
feat(niveles): añadir criterio de override por exposición
fix(plantillas): corregir trazabilidad en tasks.md
docs(agentes): aclarar estados de bloqueo
```

## Licencia

Este proyecto se publica bajo licencia **MIT** ([`LICENSE`](LICENSE)). Al
contribuir, aceptas que tu aportación se publique bajo esta misma licencia.
