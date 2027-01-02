# 09 — Adopción

Adoptar R-SDD no es rellenar todos los archivos el primer día. Es activar las
piezas que reducen el riesgo real, de forma incremental.

## 1. Principio de adopción

> **Empieza por lo mínimo que te obligue a pensar antes de codificar.**

En la mayoría de proyectos eso significa:

1. `CONSTITUTION.md` corta.
2. `PROJECT.md` con outcomes.
3. `STATE.md` actualizado cada sesión.
4. `AGENTS.md` en la raíz.
5. Una spec viva por dominio que toques.

El resto se activa cuando el riesgo lo pida.

## 2. Checklist: proyecto nuevo

- [ ] Crear `/spec` con la estructura canónica.
- [ ] Escribir `PROJECT.md` y `CONSTITUTION.md` (corta, separando obligatorio y
      recomendado).
- [ ] Crear `STATE.md` y `AGENTS.md`.
- [ ] Identificar los dominios en `PROJECT.md`. En proyectos *greenfield*, no
      crees archivos `spec/specs/<dominio>/spec.md` vacíos (fallarían en
      `rsdd check --strict`): declara los requisitos iniciales como deltas
      `ADDED` en el Cambio `001` y `rsdd change archive` generará las specs
      vivas limpias al cerrar (o bien crea cada spec viva ya con al menos un
      `### [DOM-R01]` y su `Given/When/Then`).
- [ ] Clasificar el primer trabajo con los ejes A–E.
- [ ] Ejecutar el primer cambio Nivel 2: **esqueleto andante**, puertas
      deterministas en CI y `evidence.md` completo.
- [ ] Definir el comando de verificación del proyecto.

## 3. Checklist: proyecto existente (brownfield)

- [ ] Crear `/spec`, `PROJECT.md` y `STATE.md`.
- [ ] Escribir `CONSTITUTION.md` diferenciando "cómo es hoy" y "cómo queremos que
      sea".
- [ ] Trazar un mapa rápido de dominios y marcar zonas críticas.
- [ ] No especificar nada más por adelantado.
- [ ] En el próximo cambio: redactar la spec viva del dominio afectado + tests de
      caracterización + delta.
- [ ] Aplicar las reglas nuevas solo a código nuevo o modificado.

## 4. Checklist: cada sesión de trabajo

- [ ] Leer `CONSTITUTION.md`, `STATE.md` y solo las specs/contratos afectados.
- [ ] Clasificar el trabajo (Nivel 0–3) y comprobar el override.
- [ ] Seguir el ciclo con la profundidad del nivel.
- [ ] Pasar la Capa 1 antes de revisar.
- [ ] Cerrar con el Paso 9 y actualizar `STATE.md`.

## 5. Plan de 30 días

### Semana 1 — Fundación

- Crear `/spec`, `PROJECT.md`, `CONSTITUTION.md`, `STATE.md`, `AGENTS.md`.
- Identificar 3–6 dominios.
- Definir puertas deterministas y ejecutarlas en CI.
- Hacer un cambio Nivel 1 real con el ciclo completo.

### Semana 2 — Primer cambio Nivel 2

- Elegir un cambio con decisión técnica o impacto en usuarios.
- Escribir propuesta, aclarar, diseñar, planificar, aprobar, ejecutar y cerrar.
- Completar `evidence.md` durante la ejecución, no al final.
- Revisar qué resultó útil y qué sobró.

### Semana 3 — Ajuste

- Recortar la constitución si es demasiado larga.
- Añadir plantillas o checks solo si han faltado.
- Medir: ¿cuántas preguntas abiertas se resolvieron antes de codificar?
  ¿Cuántos cambios cerraron con spec actualizada?

### Semana 4 — Consolidación

- Definir owners de dominio.
- Establecer ritual semanal de 15 minutos.
- Documentar decisiones en ADRs.
- Decidir si hace falta Nivel 3 (PRD/ROADMAP) o no.

## 6. Métricas de adopción

| Señal | Buena señal | Mala señal |
|---|---|---|
| Tiempo de clasificación | Menos de 5 minutos | Se discute media hora |
| Preguntas abiertas | Se cierran antes de diseñar | Se "resuelven" codificando |
| Tamaño de cambios | Pequeños y revisables | PRs gigantes |
| Specs vivas | Se actualizan al cerrar | Se quedan atrás |
| Agentes | Preguntan y se bloquean | Inventan y "arreglan" tests |
| Revisión | Discute diseño y riesgo | Discute estilo y sintaxis |

## 7. Objeciones frecuentes

### "No tenemos tiempo para tanta documentación"

No estás obligado a tanta. Empieza en Nivel 0–1. La ceremonia aparece cuando el
riesgo la justifica. Lo que sí cuesta tiempo es un incidente en producción sin
spec ni test de regresión.

### "Ya usamos Jira/Notion"

Perfecto. R-SDD no sustituye tu gestor: añade la capa de especificación y estado
versionada con el código. Puedes enlazar los cambios R-SDD desde tus tickets.

### "Nuestro proyecto es legacy y no tiene specs"

No especifiques todo. Especifica el dominio que vas a tocar, con tests de
caracterización, y sigue avanzando.

### "La IA ya escribe el código, ¿para qué la spec?"

Precisamente por eso. Cuanto más código se genera, más importante es saber qué
debe hacer y cómo verificarlo. La spec es el contrato que evita que el agente
invente.

### "¿No es demasiado para un equipo pequeño?"

El método está pensado para una persona + IA. El Nivel 2 es el máximo habitual;
el Nivel 3 solo en productos grandes.

### "¿Y si el agente se equivoca?"

Para eso están las puertas deterministas y la revisión independiente. El agente
no es la última línea de defensa.

## 8. Migrar desde otros enfoques

| Desde | Qué conservar | Qué adaptar |
|---|---|---|
| Spec Kit | Constitución y plantillas | Añadir clasificación A–E y deltas |
| BMAD | PRD y roles | Activar PRD solo en Nivel 3 |
| OpenSpec | Deltas y specs vivas | Añadir niveles y puertas |
| Documentos ad hoc | El conocimiento | Convertirlo en specs con ID y escenarios |
| Nada | — | Empezar por `CONSTITUTION.md`, `STATE.md` y una spec viva |

## 9. Señales de que hay que simplificar

- La clasificación tarda más que la implementación.
- La constitución supera las 2 páginas.
- Hay más de 3 cambios abiertos por persona.
- Los cambios tardan semanas en cerrarse.
- El equipo evita el método "porque no da tiempo".

Si aparece cualquiera de estas señales, **recorta**: menos artefactos, cambios
más pequeños, specs más cortas.

## 10. Regla de oro

**Adopción exitosa = menos ambigüedad, no más documentos.** Si el método no
reduce preguntas y regresiones, no lo estás aplicando bien.
