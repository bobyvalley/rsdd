# DELTA DE SPEC — Cambio 002-pulido-v021-y-licencia sobre Dominio: Artefactos

Spec viva base: `/spec/specs/artefactos/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [ART-R09] Expediente de evidencia

Motivo del cambio: aclarar que `evidence.md` no bloquea propuestas en `DRAFT` o
`CLARIFYING` antes de aprobar diseño, y precisar cómo se congela un commit en Git.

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

Motivo del cambio: unificar el formato de `Última sincronización` con fecha
`YYYY-MM-DD` verificable.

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
