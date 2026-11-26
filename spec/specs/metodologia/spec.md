# SPEC VIVA — Dominio: Metodología

Owner del dominio: Roberto Lavalle
Última sincronización: 2026-11-26 (cambio 003-capas-contratos-y-flujos)

## 1. Propósito y fronteras

- **Qué resuelve**: define qué es R-SDD, cómo se clasifica el riesgo, qué niveles
  existen, cómo se recorre el ciclo y cómo se separa presente de futuro.
- **Qué NO pertenece**: formato detallado de artefactos (dominio `artefactos`),
  protocolo de agentes (dominio `agentes`) y capas de verificación (dominio
  `verificacion`).

## 2. Requisitos funcionales y escenarios

### [MET-R01] Clasificación de riesgo en cinco ejes

Descripción: todo cambio se puntúa con 0, 1 o 2 puntos en los ejes A (alcance),
B (reversibilidad), C (incertidumbre), D (personas) y E (exposición). La suma
determina el nivel, salvo override.

- Escenario: cambio trivial
  - Given un cambio que afecta a un archivo interno y es reversible sin esfuerzo
  - When se puntúan los ejes A–E
  - Then la suma es 0 y el nivel es 0

- Escenario: cambio de alcance medio
  - Given un cambio en un dominio, reversible con esfuerzo, sin dudas y con
    usuarios finales
  - When se puntúan los ejes
  - Then A=1, B=1, C=0, D=0, E=1, la suma es 3 y el nivel es 1

- Escenario: exposición de seguridad
  - Given un cambio que afecta a autenticación de usuarios
  - When se puntúa el eje E
  - Then E=2 y se aplica override a Nivel 2 como mínimo

### [MET-R02] Niveles y artefactos activados

Descripción: la puntuación se traduce en Nivel 0 (0–2), Nivel 1 (3–4), Nivel 2
(5–7) o Nivel 3 (8–10). Cada nivel activa un conjunto mínimo de artefactos y
puertas humanas.

- Escenario: Nivel 0
  - Given un cambio con 0–2 puntos y sin override
  - When se ejecuta el ciclo
  - Then no se crea propuesta, se hace commit directo y se actualiza la spec
    viva si cambia comportamiento

- Escenario: Nivel 1
  - Given un cambio con 3–4 puntos y sin override
  - When se inicia el cambio
  - Then se crea `proposal.md`, `tasks.md` y criterios Given/When/Then; no se
    exige `design.md`

- Escenario: Nivel 2
  - Given un cambio con 5–7 puntos o con B=2 o E=2
  - When se inicia el cambio
  - Then se exige propuesta, diseño, deltas, tareas, log y aprobación humana
    antes de codificar

- Escenario: Nivel 3
  - Given un cambio con 8–10 puntos
  - When se inicia el cambio
  - Then se exige además brief/PRD, arquitectura y `ROADMAP.md`, y cada fase se
    trocea en cambios Nivel 1–2

### [MET-R03] Override por reversibilidad o exposición

Descripción: si B=2 o E=2, el cambio es como mínimo Nivel 2 aunque la suma sea
inferior a 5.

- Escenario: migración pequeña de datos
  - Given un cambio de una línea que altera datos existentes
  - When se puntúa B
  - Then B=2 y el nivel mínimo es 2

- Escenario: cambio interno con exposición baja
  - Given un cambio interno sin datos personales, seguridad ni pagos
  - When se puntúa E
  - Then E es 0 o 1 y no se aplica override por exposición

### [MET-R04] Reescalado en caliente

Descripción: si durante la aclaración o ejecución aparece un riesgo no previsto
(contrato público, migración, seguridad o varios dominios), la implementación se
detiene y el cambio se promueve al nivel correspondiente.

- Escenario: descubrimiento de contrato público
  - Given un cambio clasificado como Nivel 1
  - When durante el diseño se descubre que modifica un contrato público
  - Then se detiene la implementación, se actualiza la clasificación y se pasa a
    Nivel 2 con aprobación humana

- Escenario: fallo repetido de verificación
  - Given una tarea que falla la verificación 2–3 veces seguidas
  - When el agente no encuentra una causa corregible dentro del alcance
  - Then marca `BLOCKED` y escala al humano

### [MET-R05] Ciclo de nueve pasos

Descripción: todo cambio sigue los pasos Leer, Proponer, Aclarar, Diseñar
(Nivel 2+), Planificar, Aprobar, Ejecutar, Verificar y Unificar. La profundidad
varía con el nivel; la secuencia no.

- Escenario: cambio Nivel 1 completo
  - Given un cambio ligero con preguntas resueltas
  - When se ejecuta el ciclo
  - Then se leen constitución y estado, se propone, se aclara, se planifica, se
    aprueba si hay bloqueo, se ejecuta, se verifica y se unifica

- Escenario: preguntas abiertas
  - Given una propuesta con preguntas sin responder
  - When se intenta pasar al diseño
  - Then el paso está bloqueado hasta que las preguntas lleguen a cero

- Escenario: cierre omitido
  - Given un cambio con tareas completadas pero deltas sin fusionar
  - When se intenta marcarlo como `MERGED`
  - Then el cierre es inválido hasta fusionar, archivar y actualizar `STATE.md`

### [MET-R06] Separación presente/futuro

Descripción: las specs vivas describen el sistema actual; los cambios describen
el futuro. Los deltas son el único mecanismo para modificar una spec viva.

- Escenario: nueva funcionalidad
  - Given una spec viva sin el requisito nuevo
  - When se implementa la funcionalidad
  - Then el requisito se añade como delta `ADDED` y se fusiona al cerrar

- Escenario: modificación de comportamiento
  - Given un requisito existente que cambia
  - When se propone el cambio
  - Then se usa un delta `MODIFIED` con la versión completa y definitiva

### [MET-R07] Puertas humanas por nivel

Descripción: la aprobación humana es obligatoria para aclarar en Nivel 1+ y para
diseñar/codificar en Nivel 2+. En Nivel 3 se aprueba por fase.

- Escenario: Nivel 1 sin bloqueo
  - Given una propuesta Nivel 1 sin preguntas abiertas
  - When el agente va a ejecutar
  - Then puede continuar sin aprobación de diseño

- Escenario: Nivel 2
  - Given una propuesta y un diseño Nivel 2
  - When el agente va a escribir código de producción
  - Then necesita aprobación humana explícita registrada

### [MET-R08] Riesgo observado y reescalado al cerrar

Descripción: al cerrar, el responsable compara el riesgo declarado con el riesgo
observado en el diff final. Si el riesgo observado supera el declarado, o aparece
B=2 o E=2, se detiene el cierre, se actualiza la clasificación y se pide
aprobación humana. El nivel nunca baja.

- Escenario: exposición no prevista
  - Given un cambio declarado Nivel 1
  - When el diff final toca seguridad, datos personales o contrato público
  - Then se reescala como mínimo a Nivel 2, se detiene el cierre y se registra en
    la evidencia

- Escenario: riesgo observado menor
  - Given un cambio declarado Nivel 2
  - When el riesgo observado resulta menor
  - Then se mantiene el Nivel 2 y no se rebaja la ceremonia

- Escenario: discrepancia sin justificar
  - Given una evidencia con riesgo observado distinto del declarado
  - When no hay justificación ni aprobación
  - Then el cierre se rechaza

### [MET-R09] Packs opcionales y matriz de capacidades

Descripción: R-SDD se organiza como una matriz de capacidades donde `Core` es
obligatorio y agnóstico (Markdown y Git), mientras que packs opcionales
(`Delivery`, `Toolkit`, `Studio`) y runtimes externos dependen de `Core` sin
contradecirlo ni duplicarlo. `Core` no conoce packs ni runtimes; `Delivery` no
requiere `Toolkit` ni incluye ejecución de agentes.

- Escenario: Core sin packs
  - Given un repositorio con solo `/spec` y `AGENTS.md`
  - When se ejecuta un cambio Nivel 2 manualmente
  - Then cumple `rsdd_check.py --strict` sin activar ningún pack

- Escenario: Delivery sin tooling
  - Given un proyecto con `Core + Delivery` sin CLI
  - When redacta brief, PRD y arquitectura y los trocea en cambios Nivel 1–2
  - Then el flujo funciona íntegramente en Markdown puro

- Escenario: degradación limpia
  - Given un proyecto que retira un pack opcional
  - When continúa trabajando sobre `/spec`
  - Then todos los artefactos existentes siguen siendo válidos y editables

## 3. Invariantes

- [INV-01] Ningún cambio se clasifica después de implementarlo para justificar la
  ceremonia ya omitida.
- [INV-02] El nivel nunca baja durante la ejecución; solo sube por reescalado.
- [INV-03] Ninguna pregunta abierta convive con código de producción en Nivel 1+.
- [INV-04] Ningún cambio se marca `MERGED` sin fusionar sus deltas.
- [INV-05] La exposición (E=2) y la irreversibilidad (B=2) nunca se compensan con
  un alcance pequeño.
- [INV-06] El nivel declarado nunca baja; el riesgo observado solo puede
  mantenerlo o subirlo.
- [INV-07] Ningún cambio se cierra con una discrepancia de riesgo sin justificar.

## 4. Requisitos no funcionales (RNF)

- [MET-NF01] La clasificación de un cambio típico debe completarse en menos de 5
  minutos por una persona familiarizada con el método.
- [MET-NF02] El método debe ser aplicable con Markdown, Git y revisión humana,
  sin herramientas propietarias.
- [MET-NF03] El ciclo completo debe poder explicarse en una página.
- [MET-NF04] Las reglas de override y reescalado deben ser deterministas y no
  depender de interpretación subjetiva.

## 5. Dependencias y contratos

- Consume: formato de artefactos y estados de `spec/specs/artefactos/spec.md`.
- Consume: protocolo de agentes de `spec/specs/agentes/spec.md`.
- Consume: capas de verificación de `spec/specs/verificacion/spec.md`.
- Expone: reglas de clasificación y ciclo usadas por el validador y las
  plantillas.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-fundacion-rsdd | 2026-11-26 | Creación inicial de la metodología |
| 001-evidencia-ejecutable | 2026-11-26 | Riesgo observado y reescalado al cerrar |
| 003-capas-contratos-y-flujos | 2026-11-26 | Packs opcionales y matriz de capacidades |
