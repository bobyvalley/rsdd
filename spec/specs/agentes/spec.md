# SPEC VIVA — Dominio: Agentes

Owner del dominio: Roberto Lavalle
Última sincronización: 2026-12-04 (cambio 022-ready-check-permisos-y-traza)

## 1. Propósito y fronteras

- **Qué resuelve**: define cómo arranca un agente, qué estados reporta, qué puede
  decidir, qué debe preguntar, qué tiene prohibido, cómo se separan roles y cómo
  se comunica con humanos.
- **Qué NO pertenece**: clasificación de riesgo (dominio `metodologia`), formato
  de artefactos (dominio `artefactos`) y capas de verificación (dominio
  `verificacion`).

## 2. Requisitos funcionales y escenarios

### [AGT-R01] Protocolo de arranque con contexto mínimo

Descripción: antes de proponer o editar, el agente lee `CONSTITUTION.md`,
`STATE.md` y solo las specs y contratos de los dominios afectados. No carga todo
el repositorio por defecto.

- Escenario: petición acotada
  - Given una petición que afecta solo al dominio `auth`
  - When el agente arranca
  - Then lee constitución, estado y `specs/auth/spec.md`, y no lee otros dominios

- Escenario: petición ambigua
  - Given una petición que no permite identificar dominios
  - When el agente arranca
  - Then acota la petición o pregunta antes de cargar contexto adicional

### [AGT-R02] Estados de tarea obligatorios

Descripción: el agente reporta `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` o
`BLOCKED` con la semántica definida.

- Escenario: tarea completada sin deuda
  - Given una tarea con criterios y puertas en verde
  - When termina
  - Then reporta `DONE`

- Escenario: tarea con deuda
  - Given una tarea completada con un supuesto o riesgo pendiente
  - When termina
  - Then reporta `DONE_WITH_CONCERNS` y lo registra en `log.md`

- Escenario: falta información de producto
  - Given una tarea que requiere una decisión no escrita
  - When el agente la detecta
  - Then reporta `NEEDS_CONTEXT` con pregunta concreta y opciones

- Escenario: contradicción insalvable
  - Given una spec que contradice un test de aceptación
  - When el agente no puede resolverla dentro de su alcance
  - Then reporta `BLOCKED` y explica la contradicción

### [AGT-R03] Fronteras de autonomía

Descripción: el agente puede decidir detalles internos, debe preguntar por
comportamiento de producto, contratos, datos, dependencias y acciones
irreversibles, y tiene prohibido falsear verificaciones.

- Escenario: detalle de implementación
  - Given una decisión de nombres internos dentro del módulo
  - When el agente la toma
  - Then no requiere aprobación humana

- Escenario: cambio de contrato
  - Given una tarea que requiere modificar un contrato público
  - When el agente lo detecta
  - Then se detiene, reescala a Nivel 2 y pide aprobación

- Escenario: tentación de ajustar un test
  - Given un test de aceptación que falla
  - When el agente considera modificarlo para pasar
  - Then tiene prohibido hacerlo y debe corregir el código o marcar `BLOCKED`

### [AGT-R04] Separación de roles y mínimo privilegio

Descripción: en equipos multiagente se separan analista, arquitecto,
planificador, implementador, testing, revisor y orquestador. El implementador no
edita specs ni tests de aceptación; el revisor no implementa. El mínimo
privilegio puede declararse opcionalmente en `proposal.md` (`Red (opcional)` y
`Comandos permitidos (opcional)`) para consumo de runtimes conformes vía
`change export`, y el implementador prioriza computar mediante herramientas o
scripts deterministas antes que predecir salidas mecánicas token a token.

- Escenario: implementación
  - Given un cambio Nivel 2 aprobado
  - When el implementador ejecuta una tarea
  - Then solo escribe código de su alcance y no toca `/spec` ni tests de
    aceptación

- Escenario: revisión
  - Given un cambio terminado
  - When el revisor lo audita
  - Then usa contexto limpio y solo lectura, y compara contra spec, deltas y
    constitución

- Escenario: permisos declarativos de sandbox en proposal.md
  - Given un cambio que declara `Red (opcional): none` y `Comandos permitidos (opcional): python, git`
  - When se exporta el manifiesto del cambio
  - Then el runtime recibe los permisos mínimos declarados en `permissions` para aplicarlos en su sandbox

- Escenario: computar mediante herramientas deterministas
  - Given una tarea con transformación mecánica o verificación reproducible
  - When el agente implementa el Paso 7
  - Then invoca scripts, codemods o comandos deterministas y valida con `stdout`/`stderr` real en lugar de predecir resultados token a token

### [AGT-R05] Puertas humanas

Descripción: el humano responde preguntas de aclaración, aprueba propuestas y
diseños Nivel 2+, resuelve escalados y acepta el cierre de cambios o fases.

- Escenario: Nivel 2 antes de codificar
  - Given una propuesta y un diseño Nivel 2
  - When el agente quiere escribir código de producción
  - Then necesita aprobación humana explícita

- Escenario: Nivel 1 sin bloqueo
  - Given una propuesta Nivel 1 sin preguntas abiertas
  - When el agente ejecuta
  - Then no necesita aprobación de diseño, pero sí respetar el ciclo y el cierre

### [AGT-R06] Comunicación estructurada

Descripción: los mensajes de escalado, handoff, cierre de tarea y revisión usan
formatos canónicos que incluyen contexto, pregunta, opciones, estado y
evidencia.

- Escenario: escalado
  - Given un bloqueo
  - When el agente escribe al humano
  - Then usa el formato `[ESCALADO — NEEDS_CONTEXT | BLOCKED]` con contexto en
    una línea, pregunta concreta, opciones y recomendación

- Escenario: handoff
  - Given el final de una sesión
  - When el agente traspasa el trabajo
  - Then usa el formato `[HANDOFF DE SESIÓN]` con estado, tareas, puertas y
    archivos actualizados

- Escenario: cierre de tarea
  - Given una tarea terminada
  - When el agente reporta
  - Then incluye estado, puertas ejecutadas, archivos modificados y siguiente
    acción

### [AGT-R07] Supuestos y decisiones del agente con evidencia

Descripción: el agente registra en `log.md` o en la evidencia los supuestos
materiales que adopta, con evidencia, riesgo y reversibilidad. Si el supuesto
afecta a producto, datos, API, seguridad o es irreversible, se detiene y pregunta
antes de continuar.

- Escenario: supuesto interno
  - Given una decisión de implementación reversible dentro del alcance
  - When el agente la adopta
  - Then la registra como decisión menor con evidencia

- Escenario: supuesto de producto
  - Given un comportamiento no especificado que afecta al usuario
  - When el agente lo detecta
  - Then reporta `NEEDS_CONTEXT` y no implementa el supuesto

- Escenario: supuesto desmentido
  - Given un supuesto registrado que la verificación invalida
  - When se detecta
  - Then se actualiza la evidencia, se corrige el plan y se informa del impacto

### [AGT-R08] Adaptadores ligeros y Agent Skills por IDE/agente sin acoplar Core

Descripción: el pack opcional `Toolkit` provee adaptadores ligeros y copiables
(`packs/toolkit/adapters/`) y 5 *Agent Skills* estándar (`packs/toolkit/skills/`
según `agentskills.io`: `rsdd-bootstrap`, `rsdd-propose`, `rsdd-implement`,
`rsdd-review`, `rsdd-close`) que cubren el ciclo completo Paso 0 → Paso 9 para
distintos entornos de agentes e IDEs, instalables mediante
`rsdd init --adapter <claude|cursor|copilot|antigravity|agents-skills|claude-skills|all>`
en `.agents/skills/` y `.claude/skills/`, apuntando a `AGENTS.md`,
`spec/CONSTITUTION.md` y `spec/STATE.md` sin duplicar la normativa de `/spec`.

- Escenario: instalación opcional mediante CLI
  - Given un proyecto nuevo o existente
  - When se ejecuta `rsdd init --adapter <nombre|all>`
  - Then copia los adaptadores seleccionados en las rutas esperadas sin modificar `Core`

- Escenario: instalación de Agent Skills estándar
  - Given un proyecto nuevo o existente
  - When se ejecuta `rsdd init --adapter agents-skills --adapter claude-skills`
  - Then copia las 5 skills `SKILL.md` en `.agents/skills/` y `.claude/skills/` sin sobrescribir archivos existentes sin `--force`

- Escenario: degradación limpia
  - Given un proyecto que elimina los adaptadores de IDE o skills
  - When un agente o humano trabaja sobre el repositorio
  - Then `/spec` y `AGENTS.md` siguen siendo suficientes y autosuficientes

- Escenario: protección de personalizaciones locales
  - Given un archivo de adaptador o skill ya existente en el proyecto
  - When se ejecuta `rsdd init --adapter ...` sin `--force`
  - Then omite la sobrescritura y preserva el archivo existente

## 3. Invariantes

- [INV-01] Ningún agente aprueba su propio trabajo.
- [INV-02] Ningún agente modifica specs o tests de aceptación para hacer pasar
  una comprobación.
- [INV-03] Ningún agente despliega ni hace push a ramas protegidas sin
  aprobación.
- [INV-04] Ningún agente introduce secretos, credenciales o datos reales.
- [INV-05] Ningún agente inventa requisitos de producto.
- [INV-06] Ningún supuesto material queda sin evidencia, riesgo y decisión.
- [INV-07] Ningún supuesto de producto, datos, API o seguridad se implementa sin
  aclaración humana.

## 4. Requisitos no funcionales (RNF)

- [AGT-NF01] El reporte de cierre debe caber en una pantalla y ser accionable en
  menos de un minuto.
- [AGT-NF02] El protocolo debe ser independiente del proveedor de IA y del editor.
- [AGT-NF03] Las preguntas de escalado deben incluir 2–3 opciones con
  recomendación.
- [AGT-NF04] El agente debe poder operar con contexto mínimo sin perder
  trazabilidad.

## 5. Dependencias y contratos

- Consume: estados y artefactos de `spec/specs/artefactos/spec.md`.
- Consume: reglas de nivel de `spec/specs/metodologia/spec.md`.
- Consume: capas de verificación de `spec/specs/verificacion/spec.md`.
- Expone: `templates/agents.md` y `templates/comunicacion.md`.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-fundacion-rsdd | 2026-11-26 | Creación inicial del protocolo de agentes |
| 001-evidencia-ejecutable | 2026-11-26 | Supuestos del agente con evidencia |
| 013-adaptadores-ide-y-docs-en | 2026-11-28 | Fusión automática de deltas |
| 017-agent-skills-y-repair-brief | 2026-11-30 | Fusión automática de deltas |
| 019-skill-implement-y-flujo-sin-codigo | 2026-11-30 | Fusión automática de deltas |
| 022-ready-check-permisos-y-traza | 2026-12-04 | Fusión automática de deltas |
