# R-SDD — Risk-Scaled Spec-Driven Development

> Idioma: **Español (canónico)** | [English](README.en.md)
>
> **Desarrollo Guiado por Especificaciones Escalado al Riesgo**
>
> *La ceremonia crece con el riesgo, no con la costumbre.*

R-SDD es una metodología ligera, agnóstica de herramientas y pensada para equipos
humano-agente. Usa **un único formato de especificación** y activa más o menos
ceremonia según el riesgo real de cada cambio: un typo no necesita propuesta; una
migración de datos o un contrato público sí.

La especificación es el artefacto principal. El código se deriva de ella y se
verifica contra ella. El estado vive en archivos versionados dentro del
repositorio, no en el chat.

Este repositorio contiene:

- la **especificación normativa** de R-SDD en [`/spec`](spec/);
- el **manual operativo** en [`/docs`](docs/);
- el **kit de plantillas copiables** en [`/templates`](templates/);
- un **ejemplo mínimo completo** en [`/examples/minimal`](examples/minimal/) y un **ejemplo ejecutable con código y tests reales** en [`/examples/todo-api`](examples/todo-api/);
- **scripts** de inicialización y un **validador determinista** en [`/scripts`](scripts/).

Estado: `v1.15.0` — estable (`Core`, contratos `Runtime-Compliant`, motor
determinista, concurrencia, métricas, adaptadores IDE, `rsdd lint`/`review`,
ejemplo ejecutable `examples/todo-api/` y empaquetado PyPI). La metodología
evoluciona bajo SemVer (`ADR-0003`) y los cambios se tramitan como cambios
R-SDD.

> **Empieza en 5 minutos**: solo necesitas 4 archivos Markdown en `/spec`
> (`CONSTITUTION.md`, `PROJECT.md`, `STATE.md` y una spec viva). Todo lo demás
> (`Delivery`, `Toolkit`, `Studio` o un `Runtime` externo) es **100% opcional**.

---

## La idea central

No cambias de framework según el tamaño del proyecto. Eliges **cuántas piezas del
mismo formato activas** en función del riesgo de cada cambio.

| Nivel | Puntos | Ceremonia | Artefactos activados |
|---|---:|---|---|
| **Nivel 0** | 0–2 | Directo | Nada nuevo. Commit claro; si cambia comportamiento, se actualiza la spec viva. |
| **Nivel 1** | 3–4 | Cambio ligero | `proposal.md` corto + `tasks.md` + criterios Given/When/Then + `log.md` si hay incidencias. |
| **Nivel 2** | 5–7 | Cambio completo | Lo anterior + deltas en `/spec/specs` + `design.md` + `evidence.md` + ADR si hay decisión relevante. |
| **Nivel 3** | 8–10 | Producto / proyecto | Lo anterior + brief/PRD + arquitectura + `ROADMAP.md`; cada fase se trocea en cambios Nivel 1–2 con evidencia. |

El nivel se calcula puntuando cinco ejes de riesgo (A–E): alcance,
reversibilidad, incertidumbre, personas y exposición. Si **B = 2** o **E = 2**, el
cambio es como mínimo Nivel 2. Si aparece un riesgo no previsto durante la
ejecución, se **reescala en caliente** y se detiene la implementación.

Detalle completo: [`docs/03-escalado-por-riesgo.md`](docs/03-escalado-por-riesgo.md).

---

## El ciclo de nueve pasos

```mermaid
flowchart LR
  L["1. Leer"] --> P["2. Proponer"]
  P --> A["3. Aclarar"]
  A --> D["4. Diseñar<br/>(Nivel 2+)"]
  D --> PL["5. Planificar"]
  PL --> AP["6. Aprobar"]
  AP --> E["7. Ejecutar"]
  E --> V["8. Verificar"]
  V --> U["9. Unificar"]
  U --> L
```

El ciclo es idéntico en todos los niveles; solo cambia la profundidad de los
artefactos. El **Paso 9 (Unificar)** es innegociable: si no se fusionan los deltas
en las specs vivas, las specs dejan de reflejar la realidad y pierden su utilidad.

Detalle: [`docs/04-ciclo-de-nueve-pasos.md`](docs/04-ciclo-de-nueve-pasos.md).

---

## Verificación en tres capas

1. **Puertas deterministas** (sin IA): compilación, tipado, tests, lint, reglas de
   arquitectura y escaneo de secretos.
2. **Trazabilidad**: cada escenario Given/When/Then y cada RNF crítico tiene una
   prueba automatizada o una comprobación manual documentada.
3. **Revisión independiente**: humana o agente revisor con contexto limpio,
   auditando contra la spec, los deltas y la constitución, no contra "lo que
   parece bien".

En Nivel 2+, el cierre se demuestra con `evidence.md`: candidato congelado,
matriz criterio → verificación → evidencia, hallazgos trazables, riesgo observado
y unificación. Si una capa falla, no se avanza a la siguiente.

Detalle: [`docs/05-verificacion.md`](docs/05-verificacion.md) y
[`docs/12-evidencia-ejecutable.md`](docs/12-evidencia-ejecutable.md).

---

## Estructura del repositorio

```text
/
├── README.md               Este archivo (canónico)
├── README.en.md            Resumen y acceso en inglés
├── AGENTS.md               Protocolo para agentes que trabajan en este repo
├── CONTRIBUTING.md          Cómo proponer cambios a la metodología
├── CHANGELOG.md            Historial de versiones de R-SDD
├── VERSION                 Versión vigente de la metodología
├── docs/                   Manual explicativo (incl. docs/en/ en inglés)
├── templates/              Kit de plantillas listas para copiar
├── packs/                  Packs opcionales sobre Core (sin acoplarlo)
│   ├── delivery/           Brief, PRD, arquitectura y troceado Nivel 3 (Markdown)
│   ├── toolkit/            Flujos conversacionales, CLI ligera y GitHub Action
│   └── studio/             UI local opcional (local-first, cero dependencias)
├── examples/               Ejemplos de proyecto con R-SDD
│   ├── minimal/            Ejemplo mínimo de estructura y artefactos
│   └── todo-api/           Ejemplo ejecutable con código, tests y cierre completo
├── scripts/                Inicializador y validador de estructura
├── spec/                   Especificación normativa de R-SDD (dogfooding)
│   ├── CONSTITUTION.md
│   ├── PROJECT.md
│   ├── STATE.md
│   ├── ROADMAP.md
│   ├── GLOSSARY.md
│   ├── decisions/          ADRs de la metodología
│   ├── specs/              Specs vivas por dominio
│   ├── changes/            Cambios en curso
│   └── archive/            Cambios cerrados
├── contracts/              Contratos públicos compartidos (incl. runtime-conformance)
└── .github/                Plantillas de issues/PR y CI
```

### Normativo vs. informativo

- `/spec` es **normativo**: define qué es R-SDD y qué debe cumplir una
  implementación del método.
- `/docs` es **informativo**: explica, justifica y da ejemplos.
- `/templates` es el **kit operativo**: la forma canónica de los artefactos.
- `/examples` muestra el método aplicado de punta a punta.

Si hay contradicción, manda `/spec`.

---

## Inicio rápido

### Inicializar R-SDD en un proyecto

Windows (PowerShell):

```powershell
.\scripts\init-rsdd.ps1 -Target C:\ruta\a\tu-proyecto -Profile standard
```

Linux/macOS (bash):

```bash
./scripts/init-rsdd.sh /ruta/a/tu-proyecto standard
```

Perfiles disponibles:

| Perfil | Cuándo usarlo | Crea |
|---|---|---|
| `minimal` | Prototipo, PoC, proyecto de un fin de semana | Base + `specs/`, `changes/`, `archive/`, `AGENTS.md` |
| `standard` | App o servicio pequeño/mediano | Base + `decisions/`, `architecture/`, `/contracts` |
| `full` | Producto, varios dominios o equipos | Todo lo anterior + `product/`, `ROADMAP.md` |

Después de inicializar:

1. Rellena `spec/CONSTITUTION.md`, `spec/PROJECT.md`, `spec/STATE.md` y `AGENTS.md`.
2. Identifica los dominios en `PROJECT.md`. En proyectos nuevos (*greenfield*),
   no hace falta crear archivos `spec/specs/<dominio>/spec.md` vacíos: define los
   primeros requisitos como deltas `ADDED` en el Cambio `001`, y `rsdd change archive`
   creará automáticamente las specs vivas limpias al cerrar (si prefieres crear una
   spec viva directamente, incluye al menos un requisito `### [DOM-R01]` con
   `Given/When/Then`).
3. Clasifica el primer trabajo con la tabla de riesgo.
4. Ejecuta el primer cambio Nivel 2: **esqueleto andante**, puertas deterministas
   en CI, un flujo desplegable y `evidence.md` para el cierre.

Guía de adopción: [`docs/09-adopcion.md`](docs/09-adopcion.md).

### Instalar la CLI (`rsdd-cli`, opcional)

```bash
pip install rsdd-cli
# o desde tag de GitHub (fallback reproducible / Python 3.14):
pip install "rsdd-cli @ git+https://github.com/bobyvalley/rsdd.git@v1.15.0"
python -m rsdd --version
```

### Validar la estructura

```bash
python scripts/rsdd_check.py --spec-dir spec
```

El validador comprueba estructura mínima, requisitos con ID, escenarios
Given/When/Then, tareas trazadas y preguntas abiertas. Es una puerta determinista
para CI y para agentes.

---

## ¿Es una metodología?

Sí. R-SDD no es solo un formato de documento ni un conjunto de plantillas. Es un
**modelo operativo de desarrollo guiado por especificaciones**, compuesto por:

1. un modelo de artefactos (specs vivas, cambios, deltas, ADRs, estado);
2. un mecanismo de escalado por riesgo (ejes A–E, override, reescalado);
3. un ciclo de vida de nueve pasos con criterios de salida;
4. un sistema de verificación en tres capas con puertas deterministas;
5. un protocolo de gobierno para agentes (permisos, estados, escalado, handoff);
6. un kit de plantillas y herramientas de apoyo.

Es aplicable a software y a cualquier trabajo con criterios verificables
(documentación, marketing, procesos). Está optimizada para equipos
humano-agente, pero no exige IA: funciona también con equipos exclusivamente
humanos.

### El nombre

El nombre recomendado es **R-SDD** (*Risk-Scaled Spec-Driven Development*), en
español **Desarrollo Guiado por Especificaciones Escalado al Riesgo**. Es corto,
descriptivo, pronunciable y alineado con el repositorio.

Alternativas válidas: *Risk-Scaled SDD*, *Spec-Driven Development escalado por
riesgo*. No se recomienda un nombre basado en una herramienta (por ejemplo,
"Spec Kit para agentes") porque R-SDD es deliberadamente agnóstico.

### Relación con otros enfoques

| Enfoque | Aporte principal | Relación con R-SDD |
|---|---|---|
| **SDD** (Spec-Driven Development) | La especificación como artefacto central | R-SDD comparte la premisa y añade escalado por riesgo y protocolo de agentes |
| **Spec Kit** | Constitución, plantillas y comandos | R-SDD adopta la constitución y la separación de artefactos, sin depender de una CLI concreta |
| **BMAD** | PRD y arquitectura bajo demanda, roles de agente | R-SDD activa PRD/arquitectura solo en Nivel 3 y formaliza roles y permisos |
| **OpenSpec** | Cambios aislados como deltas sobre specs vivas | R-SDD usa ese modelo como base del ciclo y del cierre (Paso 9) |
| **PAUL** | Estados de tarea y escalado | R-SDD adopta estados (`DONE`, `NEEDS_CONTEXT`, `BLOCKED`...) y añade reescalado |
| **GSD** | Estado persistente entre sesiones | R-SDD lo materializa en `STATE.md` y `log.md` |
| **ODD** | Ceremonia proporcional al riesgo | R-SDD lo convierte en una puntuación A–E con reglas de override |

R-SDD no reemplaza a tu gestor de tareas, a tu CI ni a tu herramienta de IA: es
una **capa de método y gobierno** que hace que todos esos elementos encajen.

---

## Documentación

| Documento | Contenido |
|---|---|
| [`docs/00-introduccion.md`](docs/00-introduccion.md) | Problema, objetivos, qué es y qué no es R-SDD |
| [`docs/01-principios.md`](docs/01-principios.md) | Los diez principios no negociables |
| [`docs/02-modelo-de-artefactos.md`](docs/02-modelo-de-artefactos.md) | Estructura de `/spec`, artefactos y estados |
| [`docs/03-escalado-por-riesgo.md`](docs/03-escalado-por-riesgo.md) | Ejes A–E, niveles, override y reescalado |
| [`docs/04-ciclo-de-nueve-pasos.md`](docs/04-ciclo-de-nueve-pasos.md) | Ciclo completo y criterios de salida |
| [`docs/05-verificacion.md`](docs/05-verificacion.md) | Puertas deterministas, trazabilidad y revisión |
| [`docs/06-agentes.md`](docs/06-agentes.md) | Protocolo, roles, permisos y comunicación |
| [`docs/07-escenarios.md`](docs/07-escenarios.md) | Tipos de proyecto y de equipo |
| [`docs/08-antipatrones.md`](docs/08-antipatrones.md) | Errores frecuentes y cómo evitarlos |
| [`docs/09-adopcion.md`](docs/09-adopcion.md) | Checklists y adopción incremental |
| [`docs/10-gobernanza.md`](docs/10-gobernanza.md) | Cómo evoluciona R-SDD (versiones, RFC, ADRs) |
| [`docs/11-faq.md`](docs/11-faq.md) | Preguntas frecuentes |
| [`docs/12-evidencia-ejecutable.md`](docs/12-evidencia-ejecutable.md) | Expediente de evidencia, matriz, hallazgos y riesgo observado |
| [`docs/13-capas-y-extensiones.md`](docs/13-capas-y-extensiones.md) | Matriz de capacidades, packs opcionales y conformidad |
| [`docs/14-adopcion-brownfield.md`](docs/14-adopcion-brownfield.md) | Adopción incremental en proyectos existentes (brownfield) |
| [`docs/15-migracion-v1.md`](docs/15-migracion-v1.md) | Guía de migración desde `0.x` a `v1.0.0` |
| [`docs/16-publicacion-pypi.md`](docs/16-publicacion-pypi.md) | Instalación de `rsdd-cli` y publicación OIDC en PyPI |

Plantillas, documentación en inglés y packs opcionales:
[`templates/README.md`](templates/README.md), [`docs/en/README.md`](docs/en/README.md),
[`packs/delivery/README.md`](packs/delivery/README.md),
[`packs/toolkit/README.md`](packs/toolkit/README.md) y
[`packs/studio/README.md`](packs/studio/README.md).

---

## Estado y hoja de ruta

- `v0.1.0` — Fundación: especificación normativa, manual, plantillas, ejemplo,
  scripts y validador.
- `v0.2.0` / `v0.2.1` — Evidencia ejecutable y licencia MIT.
- `v0.3.0` — Capas opcionales (`packs/delivery/`, `packs/toolkit/prompts/`),
  contrato `contracts/runtime-conformance.md` y `--check-links`.
- `v0.4.0` — Toolkit ejecutable: CLI ligera (`packs/toolkit/cli/rsdd.py`) en
  biblioteca estándar y GitHub Composite Action (`packs/toolkit/action/`).
- `v0.5.0` — Studio local opcional (`packs/studio/`), traducción al inglés
  (`README.en.md`, `docs/en/`) y guía/ejemplo multi-repo en `contracts/`.
- `v0.6.x` — Motor determinista: validación estricta de deltas y ciclos de
  tareas, fusión automática de Paso 9 (`change archive`), compilador
  Markdown→JSON (`change export`, `contracts/change-manifest.v1.md`),
  `evidence build` y verificador `conformance`.
- `v1.0.0` — Estabilización: cierre de Fase 2 en proyecto real, contratos
  congelados (`runtime-conformance.md 1.0.0` y suite `contracts/conformance/`),
  empaquetado CLI sin dependencias (`pyproject.toml`, `rsdd --version`) y guías
  de adopción brownfield y migración.
- `v1.1.0` — Concurrencia multi-PR: `rsdd state sync [--check]` y detección de
  colisiones de deltas entre cambios activos simultáneos.
- `v1.2.0` — Métricas ejecutables de verificación (`VER-R07`): `rsdd metrics`
  (tamaño medio, tasa de reescalado, cobertura y hallazgos desde `/spec`).
- `v1.3.0` — Adaptadores IDE/agentes (`rsdd init --adapter` para Claude, Cursor,
  Copilot y Antigravity) y documentación completa en inglés (`docs/en/`).
- `v1.4.0` — Calidad semántica y revisión independiente (`VER-R12`): `rsdd lint`
  (heurísticas en specs y auditoría AST de tests), `rsdd review check-scope` y
  `rsdd review pack`.
- `v1.5.0` / `v1.5.1` — Ejemplo ejecutable con código y tests reales (`examples/todo-api/`)
  y empaquetado + publicación automatizada de `rsdd-cli` en PyPI vía OIDC.
- `v1.6.0` — Checks deterministas contra antipatrones (`VER-R08`, `VER-R12`):
  puertas con comando y resultado ejecutado, bloqueo de autorrevisión (`INV-05`),
  detección de deriva de spec en `rsdd review check-scope` (`SPEC-DRIFT-DURING-BUILD`)
  y regla explícita de falsabilidad en docs y `rsdd review pack`.
- `v1.7.0` — *Agent Skills* estándar (`agentskills.io`) instalables con
  `rsdd init --adapter agents-skills|claude-skills|all`, checklist de seguridad
  acotada al diff (`E >= 1`) y plantilla de *Implementation Repair Brief* en
  `rsdd review pack` (`AGT-R08`, `VER-R12`).
- `v1.8.0` — Trinquete *brownfield* en `rsdd lint` (`--baseline` /
  `--update-baseline`), detección automática de stack (`rsdd detect`) y
  verificación criptográfica de candidato (`rsdd conformance --verify-diff-hash`).
- `v1.9.0` — 5.ª *Agent Skill* estándar (`rsdd-implement`) cerrando el ciclo
  completo Paso 0 → Paso 9 sin código manual y guía oficial en `docs/07-escenarios.md`.
- `v1.10.0` — Escaneo ligero de secretos en `rsdd lint` (`SPEC-SECRET-LEAK` /
  `TEST-SECRET-LEAK`) y alerta de límite WIP en `rsdd metrics --max-wip`.
- `v1.11.0` — Encadenamiento jerárquico `Padre:`/`parent:` validado en
  `rsdd_check.py`, `close-check`, `state sync` y `change export`, lint de
  granularidad en `rsdd lint` y contrato versionado `evidence-input.v1`.
- `v1.12.0` — Puerta pre-implementación `rsdd change ready-check`, permisos
  declarativos de sandbox (`permissions` en `proposal.md` y `change export`),
  `execution_trace` opcional en `evidence-input.v1` y principio *computar en
  lugar de predecir*.
- `v1.13.0` — Empaquetado portable multi-entorno (`USER_BASE`/`venv`/wheel),
  módulo raíz `python -m rsdd`, soporte Java/Maven en `rsdd lint` (`*IT.java`,
  `*Tests.java`, `@Test` vacíos) y `rsdd detect` (`mvn verify`, ArchUnit,
  linters JVM, `mvn` vs `./mvnw`), validación *greenfield* en
  `rsdd_check.py --strict` y smoke test de wheel en CI.
- `v1.14.0` / `v1.14.1` — Fusión limpia de dominios nuevos en `change archive`,
  expansión `-uall` y `STATE.md` sincronizado en `review check-scope`, huella
  real de working tree en `review pack` y soporte multilínea con comillas
  invertidas en `proposal.md`.
- `v1.15.0` — Respeto a `.gitignore` en `--check-links` y `rsdd lint`,
  detección/lint Docker (`DOCKER-UNPINNED-IMAGE`, `docker compose`, `trivy`,
  `pip-audit`), `Perfil modelo` (`model_tier`) en `tasks.md`/`change export`,
  normalización de prefijo `NNN-` en `change new`, parser tolerante de
  `Padre: Ninguno (...)`, sellado garantizado `MERGED` en `change archive` y
  tolerancia de aprobación Paso 6 en `review check-scope`.
- Los cambios de método se proponen como cambios R-SDD en `spec/changes/` y se
  registran en [`CHANGELOG.md`](CHANGELOG.md).

## Contribuir y feedback

R-SDD es una metodología **abierta**, pensada para que **cualquier persona o
equipo pueda utilizarla, adaptarla y beneficiarse de ella**. Todas las críticas,
dudas, casos límite y propuestas de mejora son bienvenidas: la metodología solo
mejora cuando se pone a prueba en proyectos reales y se cuestiona lo que no
funciona.

Lee [`CONTRIBUTING.md`](CONTRIBUTING.md). En resumen: abre un issue con tu
crítica o propuesta, clasifica el riesgo, aclara las preguntas, actualiza spec +
docs + plantillas + scripts de forma coherente, y pasa el validador.

## Autoría y licencia

Creada por **Roberto Lavalle**.

Publicado bajo licencia **MIT** ([`LICENSE`](LICENSE)): puedes usar, copiar,
adaptar y distribuir libremente tanto la metodología como las plantillas y
scripts.
