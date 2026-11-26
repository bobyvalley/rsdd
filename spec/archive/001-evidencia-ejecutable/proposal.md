# PROPOSAL — [001-evidencia-ejecutable] Evidencia ejecutable y riesgo observado

Autor: Agente de evolución R-SDD | Fecha: 2026-11-26 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

R-SDD v0.1 define qué artefactos producir y cuándo, pero deja la verificación en
un nivel demasiado abstracto: “evidencia” no tiene forma canónica, el riesgo se
clasifica solo antes de ejecutar y la spec viva no declara si sigue fresca. Eso
permite cerrar cambios con tests verdes pero sin prueba de que el candidato
revisado es el candidato entregado, y permite que la spec derive sin que nadie lo
detecte.

Esta versión incorpora las lecciones de Speklay: candidato congelado, evidencia
por criterio, riesgo observado después del diff, hallazgos de revisión trazables
y frescura de specs vivas. Todo se mantiene agnóstico de herramientas.

## 2. Qué cambia

- Nuevo artefacto `evidence.md` para cambios Nivel 2+.
- Matriz de aceptación criterio → verificación → evidencia.
- Riesgo observado y reescalado obligatorio al cerrar.
- Hallazgos de revisión con ID, evidencia y disposición.
- Supuestos del agente registrados con riesgo y evidencia.
- Frescura de specs vivas y `STATE.md` como campos verificables.
- Validador, plantillas, manual, ejemplo y versión `0.2.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Afecta metodología, artefactos, verificación, agentes, docs, plantillas y validadores |
| B. Reversibilidad | 1 | Reversible con esfuerzo; cambia contratos normativos y plantillas, no datos |
| C. Incertidumbre | 1 | Se sabe qué añadir; falta ajustar el nivel de ceremonia y compatibilidad |
| D. Personas | 1 | Afecta a usuarios de la metodología y agentes que la aplican |
| E. Exposición | 1 | Usuarios finales del método; sin seguridad, pagos ni datos personales |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `metodologia`, `artefactos`, `verificacion`, `agentes`.
- Contratos públicos afectados: formato normativo de cambios y plantillas.
- Riesgo global: Medio.
- Reversibilidad: Parcial; se puede revertir con migración documental.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [ART-R09] Expediente de evidencia obligatorio en Nivel 2+.
  - Given un cambio Nivel 2 en ejecución
  - When se prepara para revisión o cierre
  - Then existe `evidence.md` con candidato, puertas, matriz, revisión, riesgo observado y unificación
- [ART-R10] Frescura de specs vivas y `STATE.md`.
  - Given un cambio cerrado que modifica una spec viva
  - When se ejecuta el Paso 9
  - Then la spec y `STATE.md` declaran la fecha y el cambio de sincronización
- [MET-R08] Riesgo observado al cerrar.
  - Given un cambio declarado Nivel 1
  - When el diff final toca seguridad, datos o contrato público
  - Then se detiene el cierre, se reescala como mínimo a Nivel 2 y se registra en evidencia
- [VER-R08] Matriz de aceptación con evidencia.
  - Given un criterio de aceptación
  - When se verifica el cambio
  - Then la matriz lo enlaza con un test o comprobación y con evidencia reproducible
- [VER-R09] Hallazgos de revisión trazables.
  - Given un revisor que detecta un problema
  - When emite el hallazgo
  - Then incluye ID, criterio, evidencia y disposición; sin evidencia no bloquea
- [AGT-R07] Supuestos del agente registrados.
  - Given un supuesto material durante la implementación
  - When afecta a producto, datos, API, seguridad o es irreversible
  - Then el agente se detiene y pregunta antes de continuar
- RNF: el nuevo expediente debe ser Markdown puro, caber en una página típica y no
  exigir herramientas propietarias.

## 6. Fuera de alcance de este cambio

- Evidencia criptográfica o firma digital obligatoria.
- Formato binario o base de datos de evidencias.
- Traducción al inglés.
- Integración con una CLI concreta.
- Cambios en licencia.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿La evidencia es un artefacto separado o parte de `log.md`?
  - Respuesta humana: separado; `evidence.md`, porque `log.md` es narrativo y la evidencia debe ser verificable.
- [x] [Q02] ¿Se exige evidencia en Nivel 1?
  - Respuesta humana: no; recomendada, obligatoria desde Nivel 2.
- [x] [Q03] ¿El riesgo observado puede bajar el nivel?
  - Respuesta humana: no; solo puede mantener o subir. Nunca se rebaja para justificar la ceremonia ya realizada.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-26 | Nivel: 2.
- Forma: petición explícita de evolución y publicación de R-SDD v0.2.
