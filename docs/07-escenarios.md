# 07 — Escenarios de proyecto y de equipo

R-SDD se adapta al contexto. Estas recetas no son obligatorias, pero evitan
reinventar la adopción en cada caso.

## 1. Según el tipo de proyecto

### 1.1 Prototipo, PoC o proyecto rápido

**Objetivo:** aprender rápido, no construir para durar.

**Riesgo típico:** un prototipo que acaba en producción sin specs.

**Receta:**

1. `PROJECT.md` de media página: hipótesis a validar y criterio de finalización
   del experimento.
2. `CONSTITUTION.md` mínima: stack permitido y regla explícita de que el código
   es desechable.
3. Trabajo en Nivel 0–1, con criterios solo para el flujo principal.
4. Mantener `STATE.md` (es barato y salva sesiones).
5. Al terminar, decisión explícita: tirar o promover. Si se promueve, se
   escriben las specs vivas con lo aprendido y se reconstruye o refactoriza con
   Nivel 2.

**No hacer:** PRD, arquitectura completa, ROADMAP por fases.

### 1.2 Proyecto nuevo pequeño (una app, un servicio, semanas)

**Receta:**

1. `PROJECT.md` y `CONSTITUTION.md` completas pero concisas.
2. Identificar dominios (3–6 habitualmente) y crear una spec viva vacía por
   dominio con su propósito.
3. Primer cambio de Nivel 2: **esqueleto andante** (arquitectura base, puertos
   principales, puertas deterministas en CI y un flujo de punta a punta
   desplegable).
4. A partir de ahí, cada funcionalidad es un cambio Nivel 1 o 2.
5. `ROADMAP.md` es opcional; basta una lista priorizada de cambios.

### 1.3 Proyecto nuevo grande (producto, meses, varios dominios)

**Receta:**

1. Nivel 3 completo: brief (problema, usuarios, outcomes medibles, riesgos) y
   PRD (épicas, requisitos funcionales y no funcionales, prioridades).
2. Arquitectura: contexto, dominios (bounded contexts), puertos, contratos entre
   módulos y decisiones clave como ADRs.
3. Separar módulos reutilizables (auth, notificaciones, facturación) como
   proyectos propios con su `/spec` y su contrato.
4. `ROADMAP.md` por fases con objetivo verificable. Cada fase se trocea en
   cambios Nivel 1–2; nunca un cambio gigante de Nivel 3 ejecutado de golpe.
5. Revisión de PRD y arquitectura al cierre de cada fase.

### 1.4 Proyecto en marcha sin specs (brownfield)

**No intentes especificar todo el sistema de golpe.** Es caro e inútil.

**Receta:**

1. `CONSTITUTION.md` en dos bloques: cómo **es** el proyecto hoy (stack y
   patrones reales) y cómo **queremos** que sea. Las reglas nuevas solo aplican a
   código nuevo o modificado.
2. `STATE.md` y `PROJECT.md` desde el primer día.
3. Especificación incremental: cuando un cambio toca un dominio sin spec, el
   primer paso es redactar la spec viva **tal como funciona hoy** (el agente lee
   el código y la propone; un humano la valida) y luego escribir el delta.
4. Tests de caracterización antes de modificar: fijan el comportamiento actual
   para detectar regresiones.
5. Priorizar las zonas que más cambian y las de mayor riesgo. Lo que nadie toca
   puede quedarse sin spec.

### 1.5 Código legado grande o crítico

Aplica lo de brownfield y añade cuatro salvaguardas:

1. Mapa aproximado de dominios y dependencias antes de intervenir.
2. Cualquier cambio en zona crítica es **mínimo Nivel 2** (override).
3. Patrón **estrangulador**: lo nuevo se construye detrás de puertos limpios y
   sustituye lo antiguo módulo a módulo.
4. Una ADR por cada decisión de migración o convivencia.

### 1.6 Mantenimiento y bugs

| Caso | Nivel | Acción |
|---|---|---|
| Bug sin cambio de comportamiento esperado | 0 | Test que lo reproduce, arreglo y commit |
| Bug que revela una spec errónea o incompleta | 1 | Delta que corrige la spec y test nacido del nuevo escenario |
| Incidente en producción | Hotfix | Arreglar primero, reconciliar en 24–48 h |

### 1.7 Proyectos que no son software

El método funciona igual con criterios verificables de verdad:

> Given 5 usuarios del perfil X, When leen la landing durante 10 segundos, Then
> al menos 4 describen correctamente la oferta y el siguiente paso.

Suele quedarse en Nivel 1.

## 2. Según el tipo de equipo

### 2.1 Una persona + IA

**Riesgo principal:** saltarse pasos por prisa.

**Reglas:**

- Aprobar la propuesta en Nivel 2+.
- Ejecutar el cierre (Paso 9).
- `STATE.md` es la memoria operativa: actualízalo al cerrar cada sesión.
- Usa un agente revisor independiente (contexto limpio) en Nivel 2+.

### 2.2 Equipo pequeño (2–8 personas)

**Reglas:**

- Un owner de specs por dominio, encargado de revisar los deltas de su área.
- Las propuestas Nivel 2+ se revisan en PR antes de escribir código.
- Las specs vivas se revisan en PR igual que el código.
- Evitar dos cambios activos sobre la misma spec viva; si es inevitable,
  coordinar el orden de fusión en `STATE.md`.
- **Flujo concurrente multi-PR sin conflictos en `STATE.md`**: los PRs de cada
  cambio trabajan dentro de `spec/changes/<id>/` sin editar `STATE.md`
  manualmente. En CI, `rsdd_check.py` detecta colisiones `ADDED`, solapamientos
  `MODIFIED`/`REMOVED` y valida la jerarquía opcional `Padre:`/`parent:`
  (sin referencias rotas, archivadas ni ciclos); `rsdd state sync` (o
  `rsdd change archive`) reconstruye automáticamente el índice `## 1. Cambios activos`
  de `STATE.md` agrupando hijos bajo su padre.
- Ritual semanal breve (15 min): `STATE.md`, cambios estancados y preguntas
  abiertas.

### 2.3 Equipo grande o varios equipos

**Reglas:**

- Cada equipo es dueño de uno o varios dominios/servicios con su propio `/spec`.
- `/contracts` compartido: cualquier cambio en un contrato público es Nivel 2
  mínimo y requiere aprobación de los equipos consumidores, versionado y periodo
  de convivencia.
- Constitución en dos capas: global de organización y local por servicio, que la
  extiende sin contradecirla.
- PRD y `ROADMAP.md` a nivel producto; grupo de arquitectura revisando ADRs
  transversales.

### 2.4 Equipo de agentes autónomos (desarrollo sin código manual)

Es posible operar R-SDD **sin que el humano escriba código ni redacte prompts
técnicos manualmente**, delegando toda la ejecución en las 5 *Agent Skills*
estándar (`rsdd init --adapter agents-skills` / `claude-skills`) o en un
runtime externo `Runtime-Compliant`:

1. **Ciclo completo en 5 skills**:
   - `rsdd-bootstrap` (Paso 0: detecta stack con `rsdd detect` y monta `/spec`)
     → `rsdd-propose` (Pasos 1–6: riesgo, aclaración, diseño, deltas y tareas)
     → `rsdd-implement` (Paso 7: ejecuta `tasks.md` respetando alcance y Capa 1)
     → `rsdd-review` (Capa 3 en sesión limpia: `review pack` + veredicto)
     → `rsdd-close` (Pasos 8–9: `evidence.md`, `archive` y `conformance`).
   - Si `rsdd-review` devuelve `revise` o `block`, su *Implementation Repair
     Brief* se entrega directamente a `rsdd-implement` en sesión limpia.
2. **Las 4 responsabilidades irrenunciables del humano**:
   - Responder preguntas abiertas (`NEEDS_CONTEXT`) sobre producto o negocio.
   - Aprobar propuestas Nivel 2+ (Paso 6) y decisiones irreversibles (`B=2`, `E=2`).
   - Validar el comportamiento observable (o revisar `evidence.md` / [`packs/studio/`](../packs/studio/README.md)).
   - Decidir publicaciones, releases y despliegues.
3. **Capa 1 reforzada como ojos técnicos**:
   - Exigir tests de comportamiento y E2E en flujos visibles desde el primer
     cambio, junto con `rsdd lint` (o `--baseline` en *brownfield*),
     `rsdd review check-scope` (`SPEC-DRIFT-DURING-BUILD`) y
     `rsdd conformance --verify-diff-hash`.
   - Para eliminar incluso el cambio manual de sesión entre `implement` y
     `review`, conecta un runtime `Runtime-Compliant` mediante `rsdd change export`
     y `rsdd evidence build`.
4. **Límite honesto**:
   - En bloqueos complejos de *brownfield* legacy (2–3 fallos consecutivos →
     `BLOCKED`), el agente se detiene: divide el cambio en partes más pequeñas o
     incorpora apoyo técnico puntual para desbloquear la causa raíz.
5. **Reglas base**:
   - Separar roles con mínimo privilegio y sandbox (ver [`06-agentes.md`](06-agentes.md)).
   - El implementador nunca edita specs aprobadas ni tests de aceptación.
   - El revisor trabaja siempre con contexto limpio.

## 3. Tabla de decisión rápida

| Situación | Nivel inicial | Artefactos mínimos |
|---|---|---|
| Typo o mensaje interno | 0 | Commit (y spec si aplica) |
| Bug con test de reproducción | 0 | Test + fix |
| Funcionalidad pequeña en un dominio | 1 | Proposal + tasks + criterios |
| Funcionalidad con decisión técnica | 2 | + design + deltas + ADR |
| Cambio de contrato público | 2 | + aprobación de consumidores |
| Migración de datos | 2–3 | + plan de migración y rollback |
| Producto nuevo | 3 | PRD + arquitectura + ROADMAP |

## 4. Regla de oro

**Adopta lo mínimo que reduzca el riesgo real.** Si una pieza del método no
aporta en tu contexto, no la actives hasta que el riesgo la justifique.
