# 02 — Modelo de artefactos

## 1. Estructura canónica

Toda la documentación operativa vive en `/spec`, en la raíz del repositorio y
versionada junto al código.

```text
/spec
  CONSTITUTION.md        Reglas obligatorias y recomendaciones del proyecto
  PROJECT.md             Problema, usuarios, objetivos, alcance y restricciones
  STATE.md               Foto actual del proyecto (lo lee todo agente al arrancar)
  ROADMAP.md             Fases e hitos (Nivel 2–3)
  GLOSSARY.md            Lenguaje ubicuo del dominio
  /decisions             ADRs: una decisión por archivo, numeradas
  /product               Brief y PRD (Nivel 3)
  /architecture          Visión, puertos, adaptadores y contratos (Nivel 2–3)
  /specs                 SPECS VIVAS: verdad actual del sistema
    /<dominio>/spec.md
  /changes               CAMBIOS EN CURSO
    /<id-cambio>/
      proposal.md
      design.md          (Nivel 2+)
      specs/             Deltas ADDED / MODIFIED / REMOVED
      tasks.md
      log.md
      evidence.md        (Nivel 2+)
  /archive               Cambios cerrados o abandonados (solo lectura)
```

En proyectos con varios repositorios o servicios reutilizables, cada servicio
mantiene su propio `/spec` y existe una carpeta o repositorio compartido
`/contracts` con las interfaces públicas (APIs, eventos, esquemas).

## 2. Artefactos y nivel de activación

| Artefacto | Propósito | Nivel | Mantenimiento |
|---|---|---|---|
| `CONSTITUTION.md` | Reglas obligatorias (bloquean merge) y recomendaciones: arquitectura, stack, calidad, seguridad, autonomía de agentes y DoD global. Máximo 1–2 páginas. | Todos | Excepcional, vía ADR |
| `PROJECT.md` | Problema, usuarios, objetivos medibles (outcomes, no features), fuera de alcance y restricciones. | Todos | Inicio y cierre de fase |
| `STATE.md` | Fase actual, cambios activos, bloqueos y preguntas abiertas. En trabajo paralelo es un índice ligero. | Todos | Cada sesión o hito |
| `GLOSSARY.md` | Lenguaje ubicuo para evitar ambigüedad entre producto, ingeniería y agentes. | 1+ | Al introducir conceptos |
| `specs/<dominio>/spec.md` | Verdad vigente del dominio: propósito, requisitos con ID, escenarios, invariantes, RNF y contratos. | Todos | Al cerrar cada cambio |
| `proposal.md` | Por qué, qué cambia, clasificación A–E, impacto, reversibilidad, fuera de alcance y preguntas abiertas. | 1+ | Al proponer y aclarar |
| `changes/<id>/specs/` | Deltas estrictos sobre la spec viva: `ADDED`, `MODIFIED`, `REMOVED`. | 2+ | Diseño y fusión final |
| `design.md` | Enfoque técnico, alternativas, puertos/adaptadores, datos, migraciones, idempotencia, seguridad, observabilidad y rollback. | 2+ | Antes de codificar |
| `tasks.md` | Tareas atómicas (1 tarea = 1 commit/PR revisable) con requisito, verificación, dependencias, asignable y estado. | 1+ | Durante la ejecución |
| `log.md` | Decisiones menores, supuestos, deuda (`DONE_WITH_CONCERNS`), desviaciones o motivo de abandono. | 1+ | Ejecución y cierre |
| `evidence.md` | Prueba del cierre: candidato congelado, puertas, matriz de aceptación, revisión, riesgo observado y unificación. | 2+ | Revisión y cierre |
| `decisions/NNNN.md` | ADR inmutable: contexto, decisión, alternativas, consecuencias. | 2+ | Por decisión relevante |
| `ROADMAP.md` y `/product` | Fases con objetivos verificables, brief y PRD. | 2–3 | Inicio y fin de fase |

## 3. Presente vs. futuro

```mermaid
flowchart LR
  subgraph Presente
    SV["Spec viva<br/>(cómo ES)"]
  end
  subgraph Futuro
    CH["Cambio<br/>(cómo SERÁ)"]
    DL["Deltas<br/>ADDED / MODIFIED / REMOVED"]
  end
  CH --> DL
  DL -->|"Paso 9: fusionar"| SV
  SV -->|"base para el siguiente cambio"| CH
```

Reglas:

1. **Nunca** se escribe el futuro directamente en la spec viva.
2. **Nunca** se deja un cambio cerrado sin fusionar sus deltas.
3. El archivo conserva la historia; la spec viva conserva la verdad actual.

## 4. Identificadores estables

- Requisitos funcionales: `<DOM>-Rnn` (por ejemplo, `AUTH-R03`).
- Requisitos no funcionales: `<DOM>-NFnn` (por ejemplo, `AUTH-NF02`).
- Invariantes: `INV-nn` dentro del dominio.
- Objetivos de producto: `OUT-nn` en `PROJECT.md`.
- Preguntas: `Qnn` en `proposal.md` o `STATE.md`.
- ADRs: `NNNN-slug.md`.
- Cambios: `NNN-slug` o `YYYYMMDD-slug`.

Los IDs no se reutilizan. Si un requisito se elimina, se marca `REMOVED` y se
conserva la referencia histórica.

## 5. Estados de un cambio

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> CLARIFYING: preguntas abiertas
  CLARIFYING --> APPROVED: preguntas a cero + aprobación (N2+)
  APPROVED --> IN_PROGRESS: tareas en ejecución
  IN_PROGRESS --> MERGED: deltas fusionados + archivado
  DRAFT --> ABANDONED: se cancela
  CLARIFYING --> ABANDONED: se cancela
  IN_PROGRESS --> ABANDONED: se cancela
  MERGED --> [*]
  ABANDONED --> [*]
```

- **DRAFT**: se está escribiendo la propuesta.
- **CLARIFYING**: hay preguntas abiertas; no se diseña ni se codifica.
- **APPROVED**: propuesta (y diseño en N2+) aprobados por un humano.
- **IN_PROGRESS**: se ejecutan tareas.
- **MERGED**: deltas fusionados, cambio archivado.
- **ABANDONED**: cancelado con motivo en `log.md` y archivado.

## 6. Estados de una tarea

| Estado | Significado |
|---|---|
| `PENDING` | No iniciada. |
| `IN_PROGRESS` | En ejecución. |
| `DONE` | Completada y verificada contra criterios y puertas. |
| `DONE_WITH_CONCERNS` | Completada con deuda, riesgo o supuesto que un humano debe revisar; registrado en `log.md`. |
| `NEEDS_CONTEXT` | Falta información de producto o negocio; detenida con pregunta concreta. |
| `BLOCKED` | Imposible continuar por dependencia, fallo externo, contradicción o test incompatible. |

## 7. El archivo

`/spec/archive/` es **solo lectura**. Contiene cambios cerrados (`MERGED`) y
abandonados (`ABANDONED`), con su `log.md` y, si aplica, su postmortem.

Nunca se deja un cambio colgado en `/changes`. Un cambio sin actividad debe:

1. Cerrarse y fusionarse, o
2. Marcarse `ABANDONED` con motivo y archivarse.

## 8. Multi-repositorio y contratos

- Cada servicio tiene su `/spec`.
- Los contratos públicos (APIs, eventos, esquemas) viven en `/contracts`
  compartido.
- Un cambio en un contrato público es **Nivel 2 mínimo** y requiere aprobación
  de los equipos consumidores, versionado y periodo de convivencia.
- La constitución puede tener dos capas: global de organización y local por
  servicio, que la extiende sin contradecirla.

## 9. Qué NO va en `/spec`

- Secretos, credenciales o datos personales reales.
- Decisiones de producto sin criterio verificable.
- Notas efímeras de chat.
- Código fuente.
- Documentación de usuario final (puede vivir en `/docs` del producto).

## 10. Regla de oro

Si dentro de seis meses solo pudieras conservar tres archivos, conserva:

1. `CONSTITUTION.md`
2. `STATE.md`
3. La spec viva del dominio más crítico.

El resto es valioso, pero esos tres son los que permiten retomar el trabajo sin
contexto previo.
