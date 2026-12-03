# SPEC VIVA — Dominio: Artefactos

Owner del dominio: Roberto Lavalle
Última sincronización: 2026-12-03 (cambio 021-parent-granularidad-y-evidence-input)

## 1. Propósito y fronteras

- **Qué resuelve**: define la estructura de `/spec`, el formato de cada artefacto,
  los deltas, la trazabilidad de tareas, el estado persistente y el archivo.
- **Qué NO pertenece**: reglas de clasificación y ciclo (dominio `metodologia`),
  permisos de agentes (dominio `agentes`) y capas de verificación (dominio
  `verificacion`).

## 2. Requisitos funcionales y escenarios

### [ART-R01] Estructura canónica de `/spec`

Descripción: la documentación operativa vive en `/spec` en la raíz del
repositorio, con archivos base y carpetas para decisiones, producto,
arquitectura, specs vivas, cambios y archivo.

- Escenario: proyecto nuevo
  - Given un repositorio sin `/spec`
  - When se inicializa R-SDD
  - Then existen `CONSTITUTION.md`, `PROJECT.md`, `STATE.md`, `GLOSSARY.md`,
    `specs/`, `changes/` y `archive/`

- Escenario: Nivel 3
  - Given un producto con varias fases
  - When se adopta R-SDD
  - Then además existen `ROADMAP.md`, `product/` y `architecture/`

### [ART-R02] Formato de spec viva

Descripción: cada dominio tiene `spec/specs/<dominio>/spec.md` con propósito y
fronteras, requisitos funcionales con ID estable y escenarios Given/When/Then,
invariantes, RNF, dependencias y contratos.

- Escenario: requisito verificable
  - Given un dominio con un comportamiento nuevo
  - When se documenta en la spec viva
  - Then el requisito tiene ID `<DOM>-Rnn`, descripción en presente y al menos
    un escenario Given/When/Then

- Escenario: frontera de dominio
  - Given un requisito que pertenece a otro dominio
  - When se revisa la spec
  - Then el requisito se mueve al dominio correcto y se declara la dependencia
    por contrato

### [ART-R03] Deltas ADDED, MODIFIED y REMOVED

Descripción: los cambios modifican specs vivas exclusivamente mediante deltas.
`ADDED` añade requisitos; `MODIFIED` reemplaza un requisito con su versión
completa; `REMOVED` elimina y justifica.

- Escenario: añadir requisito
  - Given una spec viva sin `AUTH-R04`
  - When el cambio introduce un requisito nuevo
  - Then el delta contiene un bloque `ADDED` con `AUTH-R04` y sus escenarios

- Escenario: modificar requisito
  - Given `AUTH-R03` con un comportamiento existente
  - When el cambio altera su comportamiento
  - Then el delta contiene `MODIFIED` con la versión completa y definitiva

- Escenario: eliminar requisito
  - Given un requisito obsoleto
  - When se elimina
  - Then el delta contiene `REMOVED` con el motivo y la referencia a la decisión

### [ART-R04] Tareas atómicas y trazables

Descripción: `tasks.md` contiene tareas atómicas, una por commit o PR revisable.
Cada tarea declara requisito cubierto, verificación, dependencias, asignable y
estado.

- Escenario: tarea válida
  - Given una tarea del plan
  - When se registra en `tasks.md`
  - Then incluye `Cubre:`, `Verificación:`, `Dependencias:`, `Asignable a:` y
    `Estado:`

- Escenario: cambio demasiado grande
  - Given un cambio con más de 20 tareas
  - When se planifica
  - Then se divide en cambios más pequeños

### [ART-R05] Estado persistente en `STATE.md` y encadenamiento padre-hijo

Descripción: `STATE.md` contiene la foto actual: cambios activos, última acción,
siguiente acción, bloqueos, preguntas pendientes y deuda. En trabajo secuencial
se actualiza cada sesión o hito; en trabajo concurrente multi-PR actúa como
índice reconstruible determinísticamente mediante `rsdd state sync` desde
`spec/changes/` y `spec/archive/`, preservando intactas las secciones humanas.
Opcionalmente, un `proposal.md` puede declarar `Padre: <NNN-slug|EP-XX>`
(`rsdd change new --parent`) para encadenar mini-cambios a un cambio padre o
épica; `rsdd state sync` los agrupa bajo su padre en `## 1. Cambios activos`,
`change export` expone `"parent"` y `close-check` impide cerrar un padre con
hijos activos.

- Escenario: retomar tras una sesión
  - Given un agente nuevo sin contexto conversacional
  - When lee `STATE.md` y `tasks.md`
  - Then identifica el cambio activo, la tarea siguiente y los bloqueos

- Escenario: trabajo concurrente
  - Given varios cambios activos
  - When se actualiza `STATE.md`
  - Then actúa como índice ligero y el estado fino queda en cada `tasks.md`

- Escenario: reconstrucción determinista del índice en modo concurrente
  - Given varios PRs activos en `spec/changes/` que no editaron `STATE.md` manualmente
  - When se ejecuta `rsdd state sync` (o `rsdd state sync --check` en CI)
  - Then reconstruye `## 1. Cambios activos` y la lista de archivados preservando `## 2`–`## 6` sin conflictos de merge

- Escenario: encadenamiento padre-hijo en cambios activos y STATE.md
  - Given un cambio hijo en `spec/changes/` que declara `Padre: <parent>` apuntando a un cambio activo o épica en `spec/product/epics/`
  - When se ejecutan `rsdd state sync` y `rsdd change export`
  - Then `STATE.md` agrupa al hijo bajo su padre manteniendo 6 columnas y el manifiesto JSON expone `"parent"`

### [ART-R06] Archivo y abandono

Descripción: los cambios cerrados (`MERGED`) o cancelados (`ABANDONED`) se
mueven a `spec/archive/`. Nunca se dejan cambios zombis en `changes/`.

- Escenario: cierre exitoso
  - Given un cambio con deltas fusionados y verificación completa
  - When se cierra
  - Then la carpeta se mueve a `spec/archive/<id>/` y queda en solo lectura

- Escenario: abandono
  - Given un cambio cancelado
  - When se archiva
  - Then `log.md` registra el motivo y el estado es `ABANDONED`

- Escenario: intento de edición en archivo desde herramienta o UI
  - Given una herramienta local o interfaz visual operando sobre `/spec`
  - When intenta escribir o sobrescribir un archivo dentro de `spec/archive/`
  - Then la operación se rechaza y `spec/archive/` permanece en solo lectura

### [ART-R07] ADRs inmutables

Descripción: las decisiones relevantes se registran en `spec/decisions/NNNN-slug.md`.
Una ADR no se edita; se sustituye por otra que la referencia.

- Escenario: cambio de decisión
  - Given una ADR aceptada
  - When se decide lo contrario
  - Then se crea una nueva ADR y la anterior pasa a `SUPERSEDED`

- Escenario: decisión operativa menor
  - Given una decisión sin impacto arquitectónico
  - When se ejecuta
  - Then puede registrarse en `log.md` sin crear ADR

### [ART-R08] Kit de plantillas canónico

Descripción: `templates/` contiene la forma canónica de cada artefacto. Un
cambio de formato obligatorio exige actualizar plantilla, spec, docs y ejemplo.

- Escenario: nueva sección obligatoria
  - Given una sección obligatoria nueva en la spec
  - When se implementa
  - Then la plantilla correspondiente, el manual y el ejemplo se actualizan en
    el mismo cambio

- Escenario: plantilla opcional
  - Given una sección útil pero no obligatoria
  - When se añade a la plantilla
  - Then se marca como opcional y no rompe artefactos existentes

### [ART-R09] Expediente de evidencia

Descripción: todo cambio Nivel 2+ incluye `evidence.md` antes de la revisión
independiente y el cierre, con identidad del cambio, candidato congelado,
puertas deterministas, matriz de aceptación, revisión independiente, decisiones y
supuestos, riesgo observado y unificación. En estado `DRAFT` o `CLARIFYING` su
ausencia no bloquea el avance; en Nivel 1 es recomendado y en Nivel 0 no se
exige. En Git, el candidato congelado referencia el commit revisado previo al
commit final de cierre y archivo.

- Escenario: propuesta Nivel 2 en borrador
  - Given un cambio Nivel 2 en estado `DRAFT` o `CLARIFYING` sin `evidence.md`
  - When se ejecuta el validador
  - Then emite aviso pero no error

- Escenario: cierre Nivel 2 completo
  - Given un cambio Nivel 2 en estado `APPROVED` con tareas ejecutadas
  - When se prepara para revisión y cierre
  - Then `evidence.md` contiene las ocho secciones obligatorias y referencia el
    candidato revisado

- Escenario: evidencia ausente en cambio aprobado
  - Given un cambio Nivel 2 en estado `APPROVED` sin `evidence.md`
  - When se ejecuta el validador o se intenta cerrar
  - Then el cierre se rechaza y el validador reporta error

- Escenario: candidato cambiado
  - Given una evidencia que referencia un candidato
  - When el commit o el diff cambia después de la revisión
  - Then la evidencia queda invalidada y se repite la revisión

### [ART-R10] Frescura de specs vivas y estado

Descripción: cada spec viva declara `Última sincronización: YYYY-MM-DD (cambio NNN-slug)`.
`STATE.md` declara `Última sincronización de specs: YYYY-MM-DD (NNN-slug)`. Al
cerrar, el expediente de evidencia referencia la spec sincronizada.

- Escenario: cierre con fusión
  - Given un cambio que modifica una spec viva
  - When se ejecuta el Paso 9
  - Then la spec y `STATE.md` actualizan su fecha y cambio de sincronización

- Escenario: spec sin sincronización
  - Given una spec viva sin declaración de sincronización con fecha `YYYY-MM-DD`
  - When se ejecuta el validador
  - Then se reporta el defecto estructural

- Escenario: referencia de spec
  - Given un cambio Nivel 2 con evidencia
  - When se revisa el expediente
  - Then la evidencia identifica la spec o deltas contra los que se revisó

## 3. Invariantes

- [INV-01] Ninguna spec viva contiene requisitos del futuro sin fusionar.
- [INV-02] Ningún cambio se archiva sin `log.md`; en Nivel 2+ tampoco sin
  `evidence.md`.
- [INV-03] Ningún requisito se queda sin ID estable.
- [INV-04] Ninguna tarea existe sin requisito y verificación.
- [INV-05] Ninguna ADR se edita después de aceptada.
- [INV-06] Ningún cambio Nivel 2+ se cierra sin expediente de evidencia.
- [INV-07] Ninguna spec viva se considera sincronizada sin fecha y cambio de
  referencia.
- [INV-08] Ningún expediente de evidencia es válido si el candidato cambió
  después de la revisión.

## 4. Requisitos no funcionales (RNF)

- [ART-NF01] Las plantillas deben ser Markdown puro y copiables sin edición
  estructural.
- [ART-NF02] La constitución no debe superar 1–2 páginas.
- [ART-NF03] `tasks.md` no debe superar 15–20 tareas; si lo hace, el cambio se
  divide.
- [ART-NF04] Los artefactos deben ser legibles en cualquier editor de texto y en
  GitHub.

## 5. Dependencias y contratos

- Consume: reglas de niveles de `spec/specs/metodologia/spec.md`.
- Consume: estados de tarea de `spec/specs/agentes/spec.md`.
- Consume: checklist de cierre de `spec/specs/verificacion/spec.md`.
- Expone: estructura y formatos usados por `templates/` y `scripts/rsdd_check.py`.
- Expone: contrato de `templates/evidence.md` y `spec/changes/<id>/evidence.md`.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-fundacion-rsdd | 2026-11-26 | Creación inicial del modelo de artefactos |
| 001-evidencia-ejecutable | 2026-11-26 | Evidencia obligatoria y frescura de specs |
| 002-pulido-v021-y-licencia | 2026-11-26 | Ciclo DRAFT/APPROVED de evidencia y formato de sincronización |
| 005-studio-ingles-y-multirepo | 2026-11-27 | Solo lectura de `spec/archive/` en herramientas y UI |
| 011-concurrencia-state-y-deltas | 2026-11-28 | Fusión automática de deltas |
| 021-parent-granularidad-y-evidence-input | 2026-12-03 | Fusión automática de deltas |
