<!-- R-SDD · Plantilla: AGENTS.md · Va en la raíz del repositorio del proyecto -->

# Instrucciones del repositorio para agentes de IA

Este repositorio sigue **R-SDD (Risk-Scaled Spec-Driven Development)**. La
especificación normativa vive en `/spec`. Todas las reglas siguientes son de
cumplimiento obligatorio.

## 1. Protocolo obligatorio de arranque (Paso 1)

Antes de proponer o editar código:

1. Lee `/spec/CONSTITUTION.md` y `/spec/STATE.md`.
2. Identifica qué dominios toca la petición y lee **únicamente** sus archivos en
   `/spec/specs/<dominio>/spec.md` y sus contratos en `/contracts`. No cargues
   specs de dominios no relacionados.
3. Clasifica el trabajo en Nivel 0, 1, 2 o 3 (ejes A–E). Si **B=2**
   (irreversible: datos, contratos, dinero) o **E=2** (seguridad, normativa,
   pagos, PII), aplica mínimo Nivel 2.

## 2. Reglas de ejecución y flujo

- Nivel 1+: trabaja siempre dentro de `/spec/changes/<id-cambio>/`.
- Si detectas huecos de producto o ambigüedades, **detente y pregunta** antes de
  diseñar o codificar (Paso 3). Nunca inventes requisitos.
- En Nivel 2+, **no escribas código de producción** hasta recibir aprobación
  humana explícita de `proposal.md`, `design.md` y los deltas (Paso 6).
- En Nivel 2+, completa `evidence.md` con candidato, matriz de aceptación,
  hallazgos y riesgo observado antes de cerrar.
- Si un cambio Nivel 0–1 revela riesgos de Nivel 2, detente y solicita
  reescalado inmediato.
- Ejecuta una tarea de `tasks.md` cada vez y corre todas las puertas
  deterministas de `CONSTITUTION.md` antes de marcar `DONE`.

## 3. Prohibiciones estrictas

- **NUNCA** modifiques archivos de `/spec/specs/` ni tests de aceptación para
  hacer que una prueba pase. Si crees que una spec o test es erróneo, marca la
  tarea como `BLOCKED` y explica la contradicción.
- Si una tarea falla la verificación 2–3 veces seguidas, detente y escala con
  `BLOCKED`.
- **Nunca** incluyas secretos, credenciales ni datos reales de usuarios en
  código, tests o logs.
- **Nunca** hagas push a ramas protegidas ni despliegues sin aprobación.

## 4. Lo que puedes decidir solo

- Implementación interna dentro de la arquitectura y el stack aprobados.
- Nombres internos y organización de archivos dentro del módulo.
- Tests unitarios adicionales (sin tocar los de aceptación).

## 5. Lo que debes preguntar

- Comportamiento de producto no escrito en la spec.
- Contradicciones entre spec, constitución, tests o código existente.
- Cambios en contratos públicos, modelo de datos o dependencias nuevas.
- Acciones irreversibles o con impacto en seguridad, datos o dinero.
- Fallos repetidos de verificación.

## 6. Formato de salida al terminar una tarea o sesión

Devuelve siempre:

1. Estado de la tarea: `DONE` | `DONE_WITH_CONCERNS` | `NEEDS_CONTEXT` |
   `BLOCKED`.
2. Resultado de puertas deterministas (comandos ejecutados y estado).
3. Referencia a `evidence.md` y a la matriz de aceptación (Nivel 2+).
4. Cambios realizados en archivos y actualización aplicada en `tasks.md`,
   `log.md` o `STATE.md`.
5. Si necesitas decisión humana, usa el formato: contexto (1 línea) + pregunta
   concreta + 2–3 opciones con recomendación.

## 7. Comandos de verificación del proyecto

```bash
[comando de lint]
[comando de tests de dominio]
[comando de tests de integración]
[comando de reglas de arquitectura]
[comando de escaneo de secretos]
```

Si un comando no existe todavía, indícalo y propón añadirlo a la constitución.
