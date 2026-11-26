# Delta de artefactos — 001-evidencia-ejecutable

## ADDED

### [ART-R09] Expediente de evidencia

Descripción: todo cambio Nivel 2+ incluye `evidence.md` con identidad del cambio,
candidato congelado, puertas deterministas, matriz de aceptación, revisión
independiente, decisiones y supuestos, riesgo observado y unificación. En Nivel 1
es recomendado; en Nivel 0 no se exige.

- Escenario: cierre Nivel 2 completo
  - Given un cambio Nivel 2 con tareas ejecutadas
  - When se prepara para revisión y cierre
  - Then `evidence.md` contiene las ocho secciones obligatorias y referencia el
    candidato revisado

- Escenario: evidencia ausente
  - Given un cambio Nivel 2 sin `evidence.md`
  - When se intenta cerrar
  - Then el cierre se rechaza y el validador lo reporta

- Escenario: candidato cambiado
  - Given una evidencia que referencia un candidato
  - When el commit o el diff cambia después de la revisión
  - Then la evidencia queda invalidada y se repite la revisión

### [ART-R10] Frescura de specs vivas y estado

Descripción: cada spec viva declara `Última sincronización: fecha (cambio)`.
`STATE.md` declara `Última sincronización de specs: fecha (cambio)`. Al cerrar, el
expediente de evidencia referencia la spec sincronizada.

- Escenario: cierre con fusión
  - Given un cambio que modifica una spec viva
  - When se ejecuta el Paso 9
  - Then la spec y `STATE.md` actualizan su fecha y cambio de sincronización

- Escenario: spec sin sincronización
  - Given una spec viva sin declaración de sincronización
  - When se ejecuta el validador
  - Then se reporta el defecto estructural

- Escenario: referencia de spec
  - Given un cambio Nivel 2 con evidencia
  - When se revisa el expediente
  - Then la evidencia identifica la spec o deltas contra los que se revisó
