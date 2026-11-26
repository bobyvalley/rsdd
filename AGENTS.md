# Instrucciones para agentes de IA — Repositorio R-SDD

Este repositorio define y evoluciona **R-SDD (Risk-Scaled Spec-Driven
Development)**. Se aplica R-SDD a sí mismo: la especificación normativa vive en
`/spec`, el manual en `/docs`, las plantillas en `/templates` y los ejemplos en
`/examples`.

Todas las reglas siguientes son obligatorias. Si algo no está claro, **detente y
pregunta**; no inventes requisitos ni decisiones de método.

## 1. Protocolo de arranque

Antes de proponer o editar cualquier archivo:

1. Lee `spec/CONSTITUTION.md` y `spec/STATE.md`.
2. Identifica qué dominios de la metodología toca la petición y lee **solo** sus
   specs vivas:
   - `spec/specs/metodologia/spec.md`
   - `spec/specs/artefactos/spec.md`
   - `spec/specs/agentes/spec.md`
   - `spec/specs/verificacion/spec.md`
3. Lee las plantillas y documentos afectados. No cargues todo el repositorio por
   defecto.
4. Clasifica el trabajo con los ejes A–E. Si **B = 2** o **E = 2**, aplica como
   mínimo Nivel 2.
5. Si el cambio es Nivel 1 o superior, trabaja dentro de
   `spec/changes/<id-cambio>/`.

## 2. Reglas de ejecución

- **Nivel 0**: cambio directo y acotado. Si altera comportamiento documentado,
  actualiza la spec viva en el mismo PR.
- **Nivel 1+**: crea `proposal.md` con la clasificación A–E y criterios
  Given/When/Then. No pases a diseño mientras haya preguntas abiertas.
- **Nivel 2+**: no escribas cambios de método, plantillas o scripts sin
  `design.md`, deltas, aprobación humana explícita y `evidence.md` para el cierre.
- Una tarea cada vez. Ejecuta las puertas deterministas antes de marcar `DONE`.
- Rellena la matriz criterio → verificación → evidencia durante la ejecución, no
  al final.
- Si detectas un riesgo no previsto (contrato público, migración, seguridad,
  varios dominios), detente, reescala y actualiza la evidencia.

## 3. Prohibiciones estrictas

- **NUNCA** modifiques `spec/specs/` ni el validador para hacer pasar una
  comprobación. Si crees que una spec o un check es erróneo, marca `BLOCKED` y
  explica la contradicción.
- **NUNCA** dejes docs, plantillas y spec en contradicción. Si cambia un
  requisito, actualiza las tres capas en el mismo cambio.
- **NUNCA** cierres un Nivel 2+ sin `evidence.md`, matriz de aceptación y riesgo
  observado.
- **NUNCA** introduzcas secretos, credenciales o datos reales en archivos,
  ejemplos o logs.
- **NUNCA** hagas commit, push o PR salvo que se te pida explícitamente.

## 4. Comandos de verificación

```bash
python scripts/rsdd_check.py --spec-dir spec --strict
python scripts/rsdd_check.py --spec-dir examples/minimal/spec
```

El primer comando debe pasar sin errores antes de cerrar cualquier cambio de
método. El segundo valida que el ejemplo sigue siendo coherente.

Si añades o modificas una plantilla, comprueba que el inicializador la copia
correctamente:

```powershell
.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check" -Profile full -Force
python scripts/rsdd_check.py --spec-dir "$env:TEMP\rsdd-check\spec"
```

## 5. Formato de salida

Al terminar una tarea o sesión, devuelve siempre:

1. **Estado**: `DONE` | `DONE_WITH_CONCERNS` | `NEEDS_CONTEXT` | `BLOCKED`.
2. **Puertas ejecutadas**: comando y resultado.
3. **Evidencia**: `evidence.md` y matriz de aceptación (Nivel 2+).
4. **Archivos modificados**: rutas concretas y qué cambió.
5. **Siguiente acción** y, si hace falta decisión humana, el formato de escalado:
   contexto en una línea + pregunta concreta + 2–3 opciones con recomendación.

## 6. Contexto del proyecto

- Idioma canónico: español. Las traducciones son bienvenidas, pero no sustituyen
  la versión canónica sin una ADR.
- Filosofía: mínimo contexto necesario, archivos pequeños, Markdown puro,
  herramientas agnósticas.
- La fuente de verdad del método es `/spec`; `/docs` explica, no norma.
- Los cambios de método se registran en `CHANGELOG.md` y en `spec/archive/`.
