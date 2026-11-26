# 01 — Principios no negociables

Los principios son la base de R-SDD. No son aspiraciones: son reglas que
justifican el resto del método. Si un cambio de método contradice un principio,
el cambio está mal.

## P1. La spec es el artefacto principal

**Qué significa.** La especificación describe el comportamiento esperado. El
código se deriva de ella y se verifica contra ella.

**Qué implica.**

- No hay tarea sin requisito asociado.
- No hay requisito sin criterio de aceptación verificable.
- La spec se revisa en PR igual que el código.
- Si el código y la spec discrepan, se investiga; no se asume que la spec está
  mal.

**Antipatrón.** "Ya lo explicamos en el chat." El chat no es persistente ni
revisable.

## P2. La ceremonia crece con el riesgo, no con la costumbre

**Qué significa.** El esfuerzo documental se activa según el impacto real del
cambio, no según el cargo, la prisa o la tradición.

**Qué implica.**

- Un typo es Nivel 0.
- Una migración de datos o un contrato público es Nivel 2 como mínimo.
- Copiar la ceremonia de Nivel 3 a un prototipo es un error, no una virtud.

**Antipatrón.** "Siempre hacemos PRD, así que hacemos PRD para cambiar un
mensaje de error."

## P3. Todo criterio de aceptación es verificable

**Qué significa.** Un criterio debe poder comprobarse de forma objetiva:
un test, una consulta, una métrica, una inspección documentada.

**Qué implica.**

- "Debe ser rápido" no es un criterio; "p95 < 300 ms" sí.
- "Debe ser usable" no es un criterio; "5 usuarios completan el alta sin ayuda
  en menos de 3 minutos" sí.
- Si no se puede verificar, es un deseo y va a `PROJECT.md` como objetivo, no a
  la spec como requisito.

**Antipatrón.** Criterios que solo el autor sabe interpretar.

## P4. Trazabilidad obligatoria

**Qué significa.** Cada tarea apunta a un requisito; cada requisito apunta a una
verificación. La cadena es requisito → tarea → prueba.

**Qué implica.**

- `tasks.md` incluye `Cubre:` y `Verificación:`.
- Los escenarios Given/When/Then tienen al menos una prueba o comprobación
  manual documentada.
- Los RNF críticos tienen una comprobación explícita.

**Antipatrón.** Tareas "de limpieza" sin requisito y sin criterio de done.

## P5. El estado vive en archivos, no en el chat

**Qué significa.** Cualquier persona o agente debe poder retomar el trabajo
leyendo el repositorio.

**Qué implica.**

- `STATE.md` es la foto actual: cambios activos, bloqueos, preguntas, deuda.
- `tasks.md` tiene el estado fino de cada tarea.
- `log.md` registra decisiones menores, supuestos y desviaciones.
- Al cerrar una sesión, se actualiza el estado.

**Antipatrón.** "Lo dejé a medias, pero me acuerdo de dónde iba."

## P6. Las specs son modulares

**Qué significa.** Una carpeta por dominio o capacidad, con fronteras claras,
alineadas con la arquitectura.

**Qué implica.**

- Cada dominio tiene su `spec.md` y su owner.
- La comunicación entre dominios ocurre por puertos o contratos explícitos.
- No hay una spec gigante que todo lo sepa.

**Antipatrón.** Un `spec.md` de 2.000 líneas que nadie lee y todos editan.

## P7. Contexto mínimo necesario

**Qué significa.** Un agente carga solo lo que necesita para la tarea:
`CONSTITUTION.md`, `STATE.md` y las specs/contratos de los dominios afectados.

**Qué implica.**

- No se vuelca el repositorio entero al contexto "por si acaso".
- La constitución es corta (1–2 páginas) y la spec de dominio es precisa.
- El contexto se selecciona, no se acumula.

**Antipatrón.** Pegar todo `/spec` en cada prompt y esperar que el agente
distinga lo relevante.

## P8. El agente no inventa ni hace trampas

**Qué significa.** Si falta información, el agente pregunta o se bloquea. Nunca
rellena huecos de producto ni debilita tests o specs para forzar un verde.

**Qué implica.**

- `NEEDS_CONTEXT` es un estado válido y frecuente.
- `BLOCKED` es una salida legítima ante una contradicción.
- Modificar un test de aceptación para que pase es una violación grave.
- El agente declara supuestos y los registra en `log.md`.

**Antipatrón.** "El test fallaba, así que lo ajusté." Eso es deuda disfrazada de
éxito.

## P9. Puertas deterministas antes que opinión

**Qué significa.** Compilación, tests, linters, reglas de arquitectura y escaneo
de secretos se ejecutan automáticamente antes de que un humano o un agente
revisor opine.

**Qué implica.**

- Si la Capa 1 falla, no se pasa a la revisión.
- La revisión se centra en diseño, riesgos y cumplimiento de spec, no en
  discutir si el código compila.
- Las puertas son reproducibles y están en CI.

**Antipatrón.** Revisar un PR que ni siquiera compila y gastar el tiempo en
detalles cosméticos.

## P10. Separación entre presente y futuro

**Qué significa.** Las specs vivas describen el sistema **tal como es**. Los
cambios describen **cómo va a ser**. Al cerrar un cambio, sus deltas se fusionan
en las vivas.

**Qué implica.**

- No se escribe el futuro directamente en la spec viva.
- No se deja el pasado en el cambio después de cerrarlo.
- El archivo conserva la historia; la spec viva conserva la verdad actual.

**Antipatrón.** Specs que mezclan "lo que hay" con "lo que nos gustaría" y ya no
se sabe qué está implementado.

---

## Cómo dirimir conflictos entre principios

Si dos principios chocan, prioriza en este orden:

1. **P8** (no inventar ni hacer trampas): protege la integridad del sistema.
2. **P1** (spec como artefacto principal): protege la fuente de verdad.
3. **P2** (proporcionalidad): protege la sostenibilidad del método.
4. El resto, según el contexto.

Cuando el conflicto no sea resoluble, **detente y escala**. Un método que se
fuerza pierde credibilidad.
