# SPEC VIVA — Dominio: Verificación

Owner del dominio: Roberto Lavalle
Última sincronización: 2027-01-02 (cambio 026-higiene-gitignore-docker-y-ergonomia)

## 1. Propósito y fronteras

- **Qué resuelve**: define las tres capas de verificación, las puertas
  deterministas, la trazabilidad requisito→tarea→prueba, la revisión
  independiente, el cierre y la reconciliación de hotfixes.
- **Qué NO pertenece**: clasificación de riesgo (dominio `metodologia`), formato
  de artefactos (dominio `artefactos`) y permisos de agentes (dominio `agentes`).

## 2. Requisitos funcionales y escenarios

### [VER-R01] Verificación en tres capas secuenciales

Descripción: la verificación se ejecuta en Capa 1 (determinista), Capa 2
(trazabilidad de escenarios y RNF) y Capa 3 (revisión independiente). Si una capa
falla, no se avanza a la siguiente.

- Escenario: fallo determinista
  - Given un cambio cuya compilación o tests fallan
  - When se ejecuta la verificación
  - Then no se inicia la revisión independiente y se corrige el código

- Escenario: capas completas
  - Given un cambio con Capa 1 y Capa 2 en verde
  - When se ejecuta la Capa 3
  - Then el revisor audita contra spec, deltas y constitución

### [VER-R02] Puertas deterministas definidas en la constitución

Descripción: la constitución define los comandos obligatorios de compilación,
tests, lint, reglas de arquitectura, escaneo de secretos y vulnerabilidades. Se
ejecutan en CI y antes de cualquier revisión.

- Escenario: puertas obligatorias
  - Given un cambio listo para revisión
  - When se ejecutan las puertas
  - Then todos los comandos obligatorios están en verde

- Escenario: puerta ausente
  - Given un proyecto sin comando de reglas de arquitectura
  - When se inicializa R-SDD
  - Then la constitución declara el comando pendiente o justifica su ausencia

### [VER-R03] Trazabilidad requisito → tarea → prueba

Descripción: cada escenario Given/When/Then tiene al menos un test automatizado
o una comprobación manual documentada. Los RNF críticos tienen comprobación
explícita.

- Escenario: escenario automatizable
  - Given un escenario de dominio
  - When se implementa
  - Then existe al menos un test que lo verifica

- Escenario: escenario no automatizable
  - Given un escenario que requiere inspección humana
  - When se verifica
  - Then se documenta el procedimiento y la evidencia

- Escenario: RNF crítico
  - Given un RNF de rendimiento o seguridad
  - When se verifica
  - Then existe una medición o comprobación explícita con umbral

### [VER-R04] Revisión independiente

Descripción: la revisión la hace un humano o un agente revisor sin contexto de
implementación, contra spec, deltas, constitución y criterios. No revisa contra
preferencias.

- Escenario: revisor independiente
  - Given un cambio Nivel 2
  - When se revisa
  - Then el revisor no es el implementador y no ha participado en la
    implementación

- Escenario: revisión subjetiva
  - Given una solicitud de cambio de estilo sin relación con la spec
  - When se revisa
  - Then se remite al linter y no bloquea el cambio por preferencia

### [VER-R05] Checklist de cierre

Descripción: un cambio solo pasa a `MERGED` si cumple el checklist: Capa 1 en
verde, Capa 2 completa, Capa 3 completada, `evidence.md` completo en Nivel 2+,
desviaciones en `log.md`, deltas fusionados, cambio archivado y `STATE.md`
actualizado.

- Escenario: cierre completo
  - Given un cambio con todas las capas y el checklist
  - When se cierra
  - Then se fusionan deltas, se archiva y se actualiza `STATE.md`

- Escenario: cierre incompleto
  - Given un cambio con deltas sin fusionar
  - When se intenta cerrar
  - Then el cierre se rechaza

### [VER-R06] Reconciliación de hotfix

Descripción: un hotfix de emergencia tiene un plazo máximo de 24–48 horas para
actualizar la spec viva, añadir un test de regresión, crear ADR si aplica,
escribir un postmortem breve y actualizar `STATE.md`.

- Escenario: hotfix reconciliado
  - Given un parche de emergencia en producción
  - When pasan 24–48 horas
  - Then existe spec actualizada, test de regresión y postmortem

- Escenario: hotfix sin reconciliar
  - Given un hotfix sin spec ni test de regresión
  - When se revisa el estado
  - Then aparece como deuda en `STATE.md` y bloquea el cierre de fase

### [VER-R07] Métricas de verificación

Descripción: el método define métricas útiles para detectar problemas:
escenarios sin test, tareas sin verificación, reaperturas por regresión, tasa
de reescalado, tamaño de cambios (alerta `>15` tareas según `ART-NF03`), límite
WIP de cambios activos simultáneos (`--max-wip`, por defecto `3`) y distribución
de hallazgos. El Toolkit provee `rsdd metrics` (solo lectura sobre `/spec`,
salida Markdown o `--json`) para calcularlas de forma reproducible.

- Escenario: métricas disponibles
  - Given un proyecto con varios cambios cerrados
  - When se revisan las métricas
  - Then se pueden identificar escenarios sin test y cambios demasiado grandes

- Escenario: cálculo determinista mediante `rsdd metrics`
  - Given `/spec` con specs vivas, cambios activos/archivados y expedientes `evidence.md`
  - When se ejecuta `rsdd metrics [--spec-dir spec] [--max-wip N] [--json] [--out reporte.md]`
  - Then calcula tamaño medio/máximo, tasa de reescalado, cobertura de matriz/verificación, hallazgos y alertas accionables sin modificar `/spec`

- Escenario: alerta de límite WIP en rsdd metrics
  - Given más cambios activos simultáneos en `spec/changes/` que el umbral `--max-wip`
  - When se ejecuta `rsdd metrics`
  - Then incluye `max_wip` en `changes` y emite una alerta accionable recomendando cerrar o archivar cambios antes de abrir nuevos

- Escenario: métricas como burocracia
  - Given un equipo que recopila métricas sin accionar
  - When se revisa el método
  - Then se recortan las métricas que no generan decisiones

### [VER-R08] Matriz de aceptación, puertas ejecutables y evidencia por criterio

Descripción: el expediente de evidencia contiene una tabla de `Puertas deterministas`
donde cada fila declara comando ejecutable y resultado sin fallo (con `exit_code`
opcional en `Esquema B`), una `Matriz de aceptación` con al menos una fila por
criterio de aceptación o escenario (criterio, verificación y evidencia reproducible)
y separación verificable entre `Responsable` (`implementer`) y `Revisor`
(`review.reviewer`, `INV-05`). Bajo la regla de falsabilidad, ningún criterio que
no pueda fallar bajo una condición concreta y reproducible se admite como válido.

- Escenario: criterio automatizado
  - Given un criterio cubierto por uno o varios tests
  - When se completa la matriz
  - Then cada fila indica el test o comando y su resultado

- Escenario: criterio manual
  - Given un criterio no automatizable
  - When se verifica
  - Then la fila describe el procedimiento y la evidencia registrada

- Escenario: criterio sin evidencia
  - Given un criterio sin fila o sin evidencia
  - When se revisa el expediente
  - Then el cierre se rechaza

- Escenario: compuerta declarada sin ejecución o fallida
  - Given un `evidence.md` listo para cierre (`check_pending=True`) con una fila en `Puertas deterministas` sin comando ejecutable, pendiente o con resultado fallido (`FAIL`/`exit!=0`)
  - When se valida con `rsdd_check.py` / `close-check` / `conformance` o se construye con `evidence build`
  - Then se reporta error bloqueante y se rechaza el cierre

- Escenario: autorrevisión detectada (INV-05)
  - Given un expediente o `results.json` donde `Responsable` (`implementer`) y `Revisor` (`review.reviewer`) tienen la misma identidad normalizada
  - When se ejecuta `rsdd_check.py`, `conformance` o `evidence build`
  - Then se rechaza por violar la separación de roles (`INV-05`)

### [VER-R09] Hallazgos de revisión trazables

Descripción: cada hallazgo de revisión tiene ID, severidad, criterio, evidencia y
disposición (`fixed`, `accepted`, `rejected`). Un hallazgo sin evidencia no
bloquea; los duplicados se agrupan y un riesgo aceptado requiere aprobación
humana.

- Escenario: hallazgo corregido
  - Given un revisor que detecta un fallo con evidencia
  - When el implementador lo corrige
  - Then el hallazgo queda como `fixed` con referencia a la corrección

- Escenario: hallazgo sin evidencia
  - Given un hallazgo sin prueba ni traza
  - When se evalúa
  - Then no bloquea y se marca como `rejected`

- Escenario: riesgo aceptado
  - Given un hallazgo que no se corrige
  - When se acepta el riesgo
  - Then consta como `accepted` y requiere aprobación humana explícita

### [VER-R10] Conformidad por capa y comprobación de enlaces

Descripción: R-SDD define conformidad verificable por capa (`Core-Compliant`,
`Delivery-Compliant`, `Toolkit-Compliant`, `Runtime-Compliant`) mediante
contratos públicos y puertas deterministas, e incluye la comprobación automática
de enlaces relativos entre documentos Markdown (`--check-links`), la validación
previa al cierre (`close-check`), la verificación de ejemplos ejecutables con
código y tests reales, y su ejecución en CI.

- Escenario: enlace relativo roto
  - Given un documento `.md` con enlace relativo a una ruta inexistente
  - When se ejecuta `rsdd_check.py --check-links`
  - Then reporta error indicando archivo y enlace roto

- Escenario: runtime conforme
  - Given un motor externo que ejecuta un cambio Nivel 2
  - When completa la ejecución respetando las puertas y emite `evidence.md`
  - Then pasa `rsdd_check.py --strict`

- Escenario: verificación previa al cierre (`close-check`)
  - Given un cambio Nivel 2 en `spec/changes/<id>/` con tareas pendientes o `evidence.md` incompleto
  - When se ejecuta `close-check`
  - Then reporta error y bloquea el cierre

- Escenario: validación en CI mediante acción reutilizable
  - Given un repositorio con `/spec`
  - When ejecuta la acción de CI de Toolkit
  - Then delega en `rsdd_check.py` sin alterar las reglas de `Core`

- Escenario: CI aislado para packs opcionales
  - Given un pack opcional con su propio workflow de CI (por ejemplo `Studio`)
  - When se modifican archivos del pack
  - Then su workflow valida sus pruebas sin acoplar ni ralentizar el workflow de `Core`

- Escenario: ejemplo ejecutable completo verificado en CI
  - Given un ejemplo ejecutable con código, tests automatizados y `/spec` cerrado (`examples/todo-api/`)
  - When se ejecutan sus tests, `rsdd_check.py --strict --check-links`, `conformance` y `rsdd lint --strict`
  - Then todos terminan en verde demostrando trazabilidad completa de punta a punta

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y entre cambios activos
concurrentes (`ERROR` en colisión `ADDED`, `WARN` en solapamiento
`MODIFIED`/`REMOVED`), que la jerarquía opcional `Padre:`/`parent:` apunta a
un cambio activo o épica existente sin ciclos ni referencias a `spec/archive/`
(bloqueando `close-check` si un padre tiene hijos activos), que las
dependencias de `tasks.md` forman un grafo acíclico con IDs válidos y emite
aviso si `log.md` conserva placeholders de plantilla. El Toolkit provee
validación previa a implementación (`rsdd change ready-check <id> [--json]`
comprobando completitud de `proposal.md`, `APPROVED` en Nivel 2+, cero preguntas
abiertas, cobertura completa de requisitos delta en `tasks.md` y cero hallazgos
`HIGH` de calidad/secretos), compilación determinista Markdown → JSON
(`change export`, filtrando placeholders y exportando `"parent"` y
`"permissions"` con `network` y `allowed_commands`), sincronización
determinista de `STATE.md` (`state sync [--check]`), fusión/archivo atómico de
Paso 9 (`change archive`, creando specs vivas nuevas desde plantilla si no
existen, sellando `log.md`, `evidence.md`, checklist de `tasks.md`, limpiando
`STATE.md` y registrando el evento en `## 2. Última acción relevante`),
generación de `evidence.md` desde resultados reales validados contra el contrato
versionado `evidence-input.v1` (`evidence build`, `schema_version: "1.0"`, con
`sha256` del diff cuando hay repo Git, actualización opcional de `tasks.md`,
sección opcional `## 9. Traza de ejecución` para `execution_trace` y salida
JSON `Esquema C`), verificación criptográfica opcional de la huella `sha256`
del candidato congelado (`rsdd conformance --verify-diff-hash`), CLI empaquetable
sin dependencias con `--version` y suite ejecutable de conformidad en
`contracts/conformance/`.

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: colisión concurrente entre cambios activos
  - Given dos cambios activos simultáneos en `spec/changes/` que añaden (`ADDED`) o modifican/eliminan el mismo `DOM-RXX`
  - When se ejecuta `rsdd_check.py`
  - Then reporta `ERROR` en colisión `ADDED` y `WARN` en solapamiento `MODIFIED`/`REMOVED`

- Escenario: validación de parent en cambios activos
  - Given un cambio activo con `Padre:` inexistente, ya archivado en `spec/archive/`, auto-referenciado o con ciclo, o un padre con hijos activos en `close-check`
  - When se ejecuta `rsdd_check.py` o `close-check`
  - Then reporta error bloqueante

- Escenario: ciclo en dependencias de tareas
  - Given `tasks.md` donde `T01` depende de `T02` y `T02` depende de `T01`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error de ciclo en dependencias

- Escenario: fusión determinista de Paso 9, dominio nuevo y cierre atómico
  - Given un cambio listo para cierre (incluso con un dominio nuevo sin spec viva previa) y `log.md`/`evidence.md`/`tasks.md` pendientes de sellado
  - When se ejecuta `change archive`
  - Then crea o actualiza las specs vivas desde `templates/spec-viva.md`, sella `log.md` (`MERGED` sin placeholders), `## 8. Unificación` en `evidence.md`, la checklist de `tasks.md`, archiva el cambio, sincroniza `## 1. Cambios activos` y registra el evento en `## 2. Última acción relevante` de `STATE.md`

- Escenario: reescalado detectado al construir evidencia
  - Given resultados de ejecución donde el riesgo observado supera el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`

- Escenario: exportación de `objective`, `scope` multilínea, `acceptance_criteria` y `out_of_scope` en `change export`
  - Given un `proposal.md` con `## 1. Por qué`, rutas en línea o multilínea, `## 5. Criterios de aceptación` y `## 6. Fuera de alcance`, y `CONSTITUTION.md` con posibles placeholders
  - When se ejecuta `change export`
  - Then incluye `schema_version: "1.2"`, `objective`, `scope`, `acceptance_criteria`, `out_of_scope` y `constitution_gates` sin placeholders

- Escenario: actualización de `tasks.md`, hash SHA-256 real y salida JSON en `evidence build`
  - Given `results.json` con el bloque opcional `"tasks"`, `--json`/`--json-out` y un repo Git válido
  - When se ejecuta `evidence build`
  - Then actualiza los estados de `tasks.md`, calcula `sha256` del diff en `evidence.md` y `diff_hash`, y emite el `Esquema C` (`1.3`)

- Escenario: validación de contrato evidence-input.v1 en evidence build
  - Given un JSON de entrada para `evidence build` con `schema_version` no soportada o tipos inválidos en `gates`, `matrix`, `review` o `tasks`
  - When se ejecuta `evidence build`
  - Then rechaza la entrada con `ValueError` y código de salida `1`

- Escenario: certificación de conformidad `Runtime-Compliant`, `state sync` y `--version`
  - Given la suite `contracts/conformance/`, `STATE.md` y la CLI empaquetable sin dependencias
  - When se ejecutan en CI o local
  - Then la suite certifica conformidad, `state sync --check` valida el índice de `STATE.md` y `rsdd --version` devuelve la versión vigente

- Escenario: verificación de huella sha256 del candidato congelado
  - Given un cambio con `evidence.md` que registra `sha256` de `git diff base..head`
  - When se ejecuta `rsdd conformance --change <id> --verify-diff-hash`
  - Then pasa si el `sha256` recomputado coincide con el árbol Git actual y falla si falta o fue alterado

- Escenario: puerta de preparación previa a implementación (ready-check)
  - Given un cambio activo con propuesta incompleta, sin `APPROVED` en Nivel 2+, preguntas abiertas, deltas sin tarea o hallazgo `HIGH`
  - When se ejecuta `rsdd change ready-check <id> [--json]`
  - Then devuelve código `1` con los errores detectados; y si el cambio está completo y limpio, devuelve código `0`

- Escenario: exportación de permisos declarativos de sandbox en change export
  - Given un `proposal.md` que declara `Red (opcional)` y `Comandos permitidos (opcional)` (o los omite)
  - When se ejecuta `rsdd change export <id>`
  - Then exporta `"permissions": {"network": ..., "allowed_commands": [...]}` manteniendo intacto `scope`

- Escenario: traza de ejecución por tarea en evidence-input.v1
  - Given un JSON de entrada para `evidence build` con `"execution_trace"` válido (incluyendo intentos previos con `exit_code != 0`)
  - When se ejecuta `evidence build`
  - Then valida la estructura, genera `## 9. Traza de ejecución` en `evidence.md` y propaga `"execution_trace"` al `Esquema C` sin falsos positivos en `rsdd_check.py`

### [VER-R12] Auditoría de calidad de specs/tests y paquete determinista de revisión independiente

Descripción: el Toolkit provee auditoría estática determinista sobre specs y
tests (`rsdd lint`, con soporte de trinquete *ratchet* mediante `--baseline` y
`--update-baseline` para adopción gradual en *brownfield*, escaneo ligero de
secretos `SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` sin exponer el valor según
`INV-04`, y avisos de granularidad `CHANGE-TOO-MANY-TASKS` /
`CHANGE-OVERSIZED-DELTA` en cambios activos), detección automática de stack y
puertas de Capa 1 en solo lectura (`rsdd detect`), verificación de alcance y
deriva de spec sobre el diff (`rsdd review check-scope`, con
`--allow-spec-drift` explícito para cierre) y compilación de un paquete
adversarial de contexto limpio para Capa 3 (`rsdd review pack` con 6 preguntas
adversariales incluyendo falsabilidad, checklist de seguridad acotada al diff
cuando `E >= 1` y plantilla estructurada de *Implementation Repair Brief* para
veredictos `revise` o `block`), elevando el suelo determinista sin sustituir la
revisión independiente humana o de agente limpio.

- Escenario: escenario trivial o ambiguo en spec
  - Given una spec con un `Then` vacío/trivial o un término ambiguo sin métrica numérica
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `SPEC-TRIVIAL-SCENARIO` (`HIGH`) o `SPEC-AMBIGUOUS-TERM` (`LOW`)

- Escenario: verde falso en tests
  - Given un test con aserción tautológica o una función de test Python sin aserciones (`ast`)
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `TEST-TAUTOLOGY` (`HIGH`) o `TEST-NO-ASSERTION` (`MEDIUM`)

- Escenario: fuga de secreto en spec o tests
  - Given un archivo `.md` en `/spec` activo o un archivo de test con una clave o credencial (`sk-...`, `ghp_...`, `AKIA...`, `PRIVATE KEY`)
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `SPEC-SECRET-LEAK` o `TEST-SECRET-LEAK` (`HIGH`) sin imprimir el valor del secreto en la salida

- Escenario: aviso de granularidad en cambios activos
  - Given un cambio activo en `spec/changes/` con más de 15 tareas en `tasks.md` o un delta con más de 8 requisitos / más de 3 dominios
  - When se ejecuta `rsdd lint`
  - Then reporta aviso `CHANGE-TOO-MANY-TASKS` (`MEDIUM`) o `CHANGE-OVERSIZED-DELTA` (`LOW`) sin afectar a `spec/archive/`

- Escenario: trinquete de lint en brownfield (--baseline y --update-baseline)
  - Given un proyecto con deuda heredada capturada en un archivo baseline JSON
  - When se ejecuta `rsdd lint --baseline <ruta>`
  - Then ignora la deuda heredada incluso si cambia de número de línea, falla (`exit 1`) ante cualquier hallazgo nuevo y `--update-baseline` rechaza subir deuda

- Escenario: detección automática de stack y puertas de Capa 1 (rsdd detect)
  - Given un repositorio con manifiestos de stack, linters o CI
  - When se ejecuta `rsdd detect [--root .] [--json]`
  - Then devuelve en modo solo lectura los stacks, gestores, linters, CI y comandos sugeridos para `CONSTITUTION.md`

- Escenario: violación de alcance en diff
  - Given un diff que toca `spec/archive/`, un contrato de solo lectura o una ruta fuera de `scope.allowed_paths`
  - When se ejecuta `rsdd review check-scope <id>`
  - Then devuelve código distinto de cero indicando el código y las violaciones detectadas

- Escenario: deriva de spec durante implementación
  - Given un diff de implementación que modifica `spec/specs/` o `proposal.md`/`design.md`/deltas de `spec/changes/<id>/` sin `--allow-spec-drift`
  - When se ejecuta `rsdd review check-scope <id>`
  - Then reporta violación `SPEC-DRIFT-DURING-BUILD` con código de salida `1`

- Escenario: compilación de paquete de revisión de contexto limpio
  - Given un cambio activo o archivado
  - When se ejecuta `rsdd review pack <id>`
  - Then genera un paquete con constitución, criterios, deltas, `diff_hash`, resultado de `check-scope`, checklist por criterio y 6 preguntas adversariales (incluyendo falsabilidad)

- Escenario: paquete de revisión con seguridad acotada (E>=1) y Repair Brief
  - Given un cambio con eje `E >= 1`
  - When se ejecuta `rsdd review pack <id>`
  - Then incluye la checklist de seguridad acotada al diff (`5` ítems) y la sección de veredicto (`accept`/`revise`/`block`) con plantilla de *Implementation Repair Brief*; y si `E = 0`, omite la checklist de seguridad

### [VER-R13] Empaquetado portable multi-entorno, auditoría JVM/Maven y validación greenfield

Descripción: la CLI empaquetada `rsdd-cli` funciona de forma idéntica ejecutada desde código fuente o instalada en un entorno aislado (`venv`, `--user`, `pipx`), expone el punto de entrada `python -m rsdd`, amplía `rsdd lint` y `rsdd detect` a convenciones Java/Maven (`*IT.java`, `*Tests.java`, `mvn verify`, ArchUnit y linters JVM) y permite pasar `rsdd_check.py --strict` en proyectos *greenfield* con deltas `ADDED` activos antes del primer cierre.

- Escenario: instalación portable del wheel y ejecución vía `python -m rsdd`
  - Given un wheel de `rsdd-cli` instalado en un entorno `venv` temporal fuera del directorio fuente del repositorio
  - When se ejecutan `python -m rsdd --version`, `python -m rsdd init --target <tmp> --profile standard`, `python -m rsdd check`, `python -m rsdd lint` y `python -m rsdd detect`
  - Then todos los comandos devuelven código de salida `0` y `--version` coincide exactamente con el archivo `VERSION`

- Escenario: resolución de plantillas y versión bajo `site.USER_BASE/share/rsdd`
  - Given una instalación donde `templates/` y `VERSION` están ubicados en `site.USER_BASE/share/rsdd` y no en el directorio padre de `site-packages`
  - When se invocan `_resolve_repo_root()` y `get_version()`
  - Then ambos devuelven la ruta y la versión vigentes con `0` errores de ruta

- Escenario: auditoría `rsdd lint` en tests de integración Java (`*IT.java` y `*Tests.java`)
  - Given un proyecto Java con un archivo `OrderIT.java` que contiene `assertTrue(true)` y un archivo `EmptyTests.java` con un método `@Test` sin llamadas de aserción
  - When se ejecuta `rsdd lint`
  - Then reporta `TEST-TAUTOLOGY` (`HIGH`) en `OrderIT.java` y `TEST-NO-ASSERTION` (`MEDIUM`) en `EmptyTests.java`

- Escenario: detección enriquecida de Maven en `rsdd detect`
  - Given un repositorio con `pom.xml` que incluye `maven-failsafe-plugin` o `testcontainers`, `archunit` y `maven-checkstyle-plugin`, sin archivos `mvnw` ni `mvnw.cmd`
  - When se ejecuta `rsdd detect --json`
  - Then sugiere `mvn verify`, puerta de `Arquitectura`, linter `checkstyle` y utiliza `mvn` sin sugerir `./mvnw`

- Escenario: validación estricta en proyecto greenfield antes del primer `archive`
  - Given un repositorio nuevo con `0` specs vivas en `spec/specs/*/spec.md`, `0` cambios en `spec/archive/` y al menos `1` cambio activo en `spec/changes/` con deltas `ADDED`
  - When se ejecuta `rsdd_check.py --spec-dir spec --strict`
  - Then devuelve código de salida `0` con `0` avisos por falta de specs vivas; y cuando no hay cambios activos con deltas `ADDED`, mantiene el aviso `WARN`

### [VER-R14] Fusión limpia de dominios nuevos y ergonomía de revisión sobre working tree

Descripción: `rsdd change archive` inicializa specs vivas nuevas sin los bloques placeholder `[DOM-R01]`/`[DOM-R02]` ni la fila `[NNN-slug]` de la plantilla (evitando la pérdida silenciosa de requisitos `ADDED` con prefijo `DOM` y garantizando `0` hallazgos `SPEC-TRIVIAL-SCENARIO` en `rsdd lint --strict`); `rsdd review check-scope` expande directorios untracked con `git status --porcelain -uall` y admite `STATE.md` sincronizado por `rsdd state sync` (bloqueable con `--strict-state`); `rsdd change export` y `rsdd review pack` respetan el nivel escalado declarado en `proposal.md` (`max(classified, declared)`) y calculan una huella `sha256` real del working tree (cambios rastreados y archivos untracked) cuando no se indica `--base`.

- Escenario: Archivo de dominio nuevo con requisitos `DOM-R01` y `DOM-R02` pasa `rsdd lint --strict`
  - Given un cambio activo listo para cierre sobre un dominio nuevo sin spec viva previa cuyos deltas `ADDED` definen `[DOM-R01]` y `[DOM-R02]`
  - When se ejecuta `rsdd change archive <id>` y a continuación `rsdd lint --strict`
  - Then la spec viva creada contiene los requisitos reales `[DOM-R01]` y `[DOM-R02]` sin placeholders de plantilla ni fila `[NNN-slug]` y `rsdd lint --strict` reporta `0` hallazgos `SPEC-TRIVIAL-SCENARIO`

- Escenario: `check-scope` expande directorios untracked y tolera `STATE.md` sincronizado
  - Given un repo Git con archivos nuevos dentro de un directorio untracked permitido en `scope.allowed_paths` y con `spec/STATE.md` actualizado por `rsdd state sync`
  - When se ejecuta `rsdd review check-scope <id>` sin `--files`
  - Then devuelve `compliant = True`; y si `STATE.md` está desfasado o se invoca con `--strict-state`, reporta violación `OUT-OF-SCOPE`

- Escenario: Nivel escalado y `diff_hash` real de working tree en `export` y `review pack`
  - Given un cambio Nivel 2 escalado deliberadamente desde suma A–E igual a `3` con cambios sin commitear (rastreados y untracked)
  - When se ejecutan `rsdd change export <id>` y `rsdd review pack <id>` sin `--base`
  - Then reportan `level = 2` y `review pack` emite un `diff_hash` `sha256` distinto del hash vacío que refleja el contenido real del working tree

### [VER-R15] Lectura multilínea de listas de rutas y comandos en `proposal.md`

Descripción: `_extract_path_list()` en `rsdd_engine.py` lee listas de
`Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos` tanto en
una línea y en sub-viñetas (`  - \`...\``) como en líneas de continuación
sangradas (con espacios o tabuladores normalizados a 4 espacios) que contengan
exclusivamente valores entre comillas invertidas y separadores `,`, `.`, `y` o
`and`, deduplicando resultados en orden. Las continuaciones sin comillas
invertidas, la prosa intermedia, las líneas vacías, la sangría insuficiente o
igual a la sub-viñeta y las cabeceras `Ninguna restricción` no se incorporan
como rutas ni comandos, preservando el esquema `change-manifest.v1` `1.2` y la
protección `CONTRACT-READONLY` en `rsdd review check-scope`.

- Escenario: Continuaciones sangradas en `Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos`
  - Given un `proposal.md` con valores entre comillas invertidas repartidos en 2 o más líneas sangradas con espacios o tabuladores, incluyendo conectores `,`, `.`, `y`, `and`, etiqueta vacía o sub-viñetas con continuación
  - When se ejecuta `rsdd change export <id>`
  - Then `scope.allowed_paths`, `scope.read_only_contracts` y `permissions.allowed_commands` incluyen 100 % de los valores en orden y sin duplicados

- Escenario: Guardas negativas ante prosa, líneas vacías, sangría no creciente y sin restricción
  - Given un `proposal.md` con una línea de prosa intermedia, texto sin comillas invertidas, una línea vacía, falta de sangría, igual sangría que una sub-viñeta o la cabecera `Ninguna restricción`
  - When se invoca `_extract_path_list()`
  - Then detiene la lectura de continuaciones en el corte, devuelve `[]` ante `Ninguna restricción` y solo añade nuevos elementos si aparece una sub-viñeta (`- \`...\``) válida

- Escenario: Control de alcance y protección de contratos en líneas de continuación
  - Given un cambio que declara `src/a/**`, `src/b/**` y `tests/**` en `Rutas permitidas` y `contracts/a.md`, `contracts/b.md` en `Contratos de solo lectura` en líneas sangradas de continuación
  - When se ejecuta `rsdd review check-scope <id>`
  - Then acepta un archivo en `src/b/`, reporta `OUT-OF-SCOPE` para rutas fuera de las 3 declaradas y reporta `CONTRACT-READONLY` al modificar `contracts/b.md`

### [VER-R16] Higiene `.gitignore`, soporte Docker/multi-modelo y ergonomía del flujo

Descripción: `scripts/rsdd_check.py` expone `iter_project_files()` respetando
`.gitignore` (mediante `git ls-files --cached --others --exclude-standard` en
repositorios Git y recorrido `os.walk` con soporte de `.gitignore` fuera de Git)
para `check --check-links` y `lint --root`, y `parse_proposal_parent()` acepta
valores negativos con nota explicativa (`Ninguno (...)`, `None (...)`,
`N/A ...`) así como identificadores entre comillas invertidas con paréntesis.
`rsdd change new` normaliza un prefijo numérico `NNN-` coincidente con el
consecutivo y rechaza prefijos desajustados; `rsdd change export` expone el
campo opcional `"model_tier"` (`architect` | `executor` | `null`) desde
`Perfil modelo:` en `tasks.md`; `rsdd detect` detecta stacks `docker` y
`pip-audit`; `rsdd lint` audita imágenes Docker sin versión pineada
(`DOCKER-UNPINNED-IMAGE`, `MEDIUM`, integrado en `--baseline`);
`rsdd change archive` garantiza el sellado de `Estado final del cambio: MERGED`
en `log.md`; y `rsdd review check-scope` tolera cambios en `proposal.md`
limitados a la aprobación Paso 6 (`Estado -> APPROVED` y `## 8. Aprobación`,
desactivable con `--strict-proposal`) manteniendo intacta la protección
`SPEC-DRIFT-DURING-BUILD` y `CONTRACT-READONLY`.

- Escenario: Exclusión de rutas en `.gitignore` en `--check-links` y `rsdd lint`
  - Given un proyecto con `.gitignore` ignorando `data/` que contiene archivos `.md` con enlaces rotos, tests defectuosos y Dockerfiles `:latest`
  - When se ejecutan `rsdd check --check-links` y `rsdd lint --root .`
  - Then no se reportan hallazgos sobre archivos dentro de `data/` y sí se detectan defectos en rutas no ignoradas

- Escenario: Normalización `NNN-` en `change new` y parser tolerante de `Padre`
  - Given un repositorio con siguiente cambio `001` y una propuesta con `- Padre (opcional): Ninguno (cambio raíz)`
  - When se ejecutan `rsdd change new 001-demo`, `rsdd change new 099-demo` y `parse_proposal_parent()`
  - Then `001-demo` se crea sin duplicar prefijo, `099-demo` falla con mensaje claro y `parse_proposal_parent()` devuelve `None`

- Escenario: Sellado `MERGED` en `change archive` y aprobación Paso 6 en `check-scope`
  - Given un `log.md` sin línea `Estado final del cambio:` y un diff Git de `proposal.md` con solo `Estado: DRAFT -> APPROVED` y `## 8. Aprobación`
  - When se ejecutan `rsdd change archive`, `rsdd conformance` y `rsdd review check-scope`
  - Then `archive` añade `Estado final del cambio: MERGED` certificando `RUNTIME-COMPLIANT`, y `check-scope` acepta la aprobación pura Paso 6 pero rechaza alteraciones normativas o el flag `--strict-proposal`

- Escenario: `model_tier` en `tasks.md`, detección Docker/`pip-audit` y lint `DOCKER-UNPINNED-IMAGE`
  - Given tareas con `Perfil modelo: architect|executor` y un repo con `docker-compose.yml`, `.env.example`, `Dockerfile` con `:latest` y `pip-audit`
  - When se ejecutan `rsdd change export`, `rsdd detect` y `rsdd lint`
  - Then el manifiesto incluye `"model_tier"`, `detect` sugiere `docker compose`, `trivy config .` y `pip-audit`, y `lint` reporta `DOCKER-UNPINNED-IMAGE` (`MEDIUM`) compatible con `--baseline`

## 3. Invariantes

- [INV-01] Ninguna capa se salta si la anterior no está en verde.
- [INV-02] Ningún test de aceptación se modifica para hacer pasar una
  comprobación.
- [INV-03] Ningún cambio se cierra sin fusión y archivo.
- [INV-04] Ningún hotfix queda sin reconciliación más de 48 horas.
- [INV-05] Ninguna revisión independiente la realiza el implementador.
- [INV-06] Ningún criterio de aceptación se cierra sin fila en la matriz y
  evidencia reproducible.
- [INV-07] Ningún hallazgo sin evidencia bloquea el cierre; ningún riesgo
  aceptado queda sin aprobación humana.
- [INV-08] Ningún cierre Nivel 2+ se considera completo sin candidato congelado y
  riesgo observado.

## 4. Requisitos no funcionales (RNF)

- [VER-NF01] Las puertas deterministas deben ejecutarse en CI en menos de 10
  minutos para un cambio típico.
- [VER-NF02] La matriz requisito→tarea→prueba debe poder reconstruirse con
  búsquedas de texto en el repositorio.
- [VER-NF03] La verificación no debe depender de un proveedor de IA.
- [VER-NF04] El checklist de cierre debe caber en una página.

## 5. Dependencias y contratos

- Consume: artefactos y estados de `spec/specs/artefactos/spec.md`.
- Consume: protocolo de agentes de `spec/specs/agentes/spec.md`.
- Consume: reglas de nivel de `spec/specs/metodologia/spec.md`.
- Expone: `scripts/rsdd_check.py`, `templates/tasks.md`, `templates/evidence.md`
  y `templates/postmortem.md`.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 000-fundacion-rsdd | 2026-11-26 | Creación inicial de la verificación en tres capas |
| 001-evidencia-ejecutable | 2026-11-26 | Matriz de aceptación y hallazgos trazables |
| 002-pulido-v021-y-licencia | 2026-11-26 | Matriz con una o más filas por criterio o escenario |
| 003-capas-contratos-y-flujos | 2026-11-26 | Conformidad por capa y comprobación de enlaces |
| 004-toolkit-cli-y-github-action | 2026-11-27 | Comprobación previa al cierre (`close-check`) y Action CI |
| 005-studio-ingles-y-multirepo | 2026-11-27 | CI aislado para packs opcionales |
| 006-motor-determinista-deltas-y-manifiesto | 2026-11-27 | Consistencia de deltas, grafo de tareas y conformidad ejecutable |
| 007-alcance-y-objetivo-en-manifiesto | 2026-11-27 | Fusión automática de deltas |
| 008-fricciones-fase2-speklay | 2026-11-27 | Fusión automática de deltas |
| 009-cierre-atomico-y-bugs-motor | 2026-11-27 | Fusión automática de deltas |
| 010-estabilizacion-v100 | 2026-11-28 | Fusión automática de deltas |
| 011-concurrencia-state-y-deltas | 2026-11-28 | Fusión automática de deltas |
| 012-metricas-verificacion | 2026-11-28 | Fusión automática de deltas |
| 014-calidad-semantica-y-revision | 2026-11-28 | Fusión automática de deltas |
| 015-ejemplo-ejecutable-y-pypi | 2026-11-28 | Fusión automática de deltas |
| 016-checks-antipatrones-y-falsabilidad | 2026-11-30 | Fusión automática de deltas |
| 017-agent-skills-y-repair-brief | 2026-11-30 | Fusión automática de deltas |
| 018-ratchet-detect-y-diff-hash | 2026-11-30 | Fusión automática de deltas |
| 020-secretos-lint-y-alerta-wip | 2026-12-02 | Fusión automática de deltas |
| 021-parent-granularidad-y-evidence-input | 2026-12-03 | Fusión automática de deltas |
| 022-ready-check-permisos-y-traza | 2026-12-04 | Fusión automática de deltas |
| 023-packaging-windows-y-java-maven | 2026-12-19 | Fusión automática de deltas |
| 024-archive-y-review-ergonomia | 2026-12-20 | Fusión automática de deltas |
| 025-listas-multilinea-proposal | 2026-12-29 | Fusión automática de deltas |
| 026-higiene-gitignore-docker-y-ergonomia | 2027-01-02 | Fusión automática de deltas |
