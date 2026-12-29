# 05 — Verificación y puertas deterministas

## 1. Por qué tres capas

La verificación tiene dos enemigos:

- **La subjetividad**: discutir estilo antes de saber si el código compila.
- **El coste**: gastar tokens y tiempo humano en revisar lo que una máquina
  puede comprobar.

R-SDD separa la verificación en tres capas secuenciales. Si una capa falla, no se
avanza a la siguiente.

```mermaid
flowchart LR
  C1["Capa 1<br/>Puertas deterministas"] -->|verde| C2["Capa 2<br/>Trazabilidad de escenarios y RNF"]
  C2 -->|verde| C3["Capa 3<br/>Revisión independiente"]
  C1 -->|falla| F["Corregir código"]
  C2 -->|falla| F
  C3 -->|falla| F
```

## 2. Capa 1 — Puertas deterministas

Comprobaciones automáticas, sin IA y reproducibles:

| Puerta | Qué comprueba | Ejemplo de comando |
|---|---|---|
| Compilación y tipado | Que el proyecto construye sin errores ni warnings silenciados | `npm run build`, `dotnet build`, `cargo check` |
| Tests de dominio y unidad | Comportamiento de las reglas de negocio | `npm test` |
| Tests de integración | Adaptadores, base de datos, contratos | `npm run test:int` |
| Lint y formato | Consistencia y errores estáticos | `npm run lint`, `ruff check` |
| Reglas de arquitectura | Que el dominio no importa infraestructura ni librerías prohibidas | `dep-cruiser`, `archunit`, `import-linter` |
| Escaneo de secretos | Que no se filtran credenciales | `gitleaks`, `trufflehog` |
| Vulnerabilidades | Dependencias conocidas como inseguras | `npm audit`, `pip-audit` |

Estas puertas se definen en `CONSTITUTION.md` y se ejecutan en CI. Un cambio no
pasa a revisión si la Capa 1 no está en verde.

## 3. Capa 2 — Trazabilidad de escenarios y RNF

Cada escenario Given/When/Then debe corresponder al menos a:

- un test automatizado, o
- una comprobación manual documentada, si no es automatizable.

La matriz explícita vive en `evidence.md` (Nivel 2+) o en `log.md` (Nivel 1):

```text
Requisito → Tarea → Prueba / comprobación → Evidencia
```

Cada fila debe permitir responder: ¿qué se comprobó, con qué y con qué resultado?

### Cómo distribuir los tests

En arquitectura hexagonal o similar:

- **Reglas de negocio**: tests de dominio rápidos, sin infraestructura.
- **Adaptadores**: tests de integración con la tecnología real o un sustituto
  fiel.
- **Flujos críticos**: pocos tests de punta a punta, bien elegidos.
- **RNF críticos**: comprobación explícita (rendimiento, seguridad,
  idempotencia, observabilidad).

### Qué hacer si un escenario no es automatizable

1. Documenta el motivo.
2. Define un procedimiento manual reproducible.
3. Registra la evidencia (captura, informe, resultado).
4. Marca el requisito como verificado manualmente.

## 4. Capa 3 — Revisión independiente

La revisión la hace un humano o un agente revisor **sin contexto de
implementación**. Audita exclusivamente contra:

- la spec viva y los deltas;
- la constitución;
- los criterios de aceptación;
- los riesgos declarados.

No audita contra "lo que parece bien" ni contra preferencias personales.

### Reglas de independencia

- Quien implementa no aprueba su propio PR.
- Quien escribe tests de aceptación no es quien implementa, si es posible.
- El revisor recibe la spec y el diff, no la conversación que llevó al código.
- El revisor puede consultar el diseño, pero no debe reescribir la
  implementación.

### Hallazgos trazables

Cada hallazgo tiene ID, severidad, criterio, evidencia y disposición (`fixed`,
`accepted` o `rejected`). Un hallazgo sin evidencia no bloquea; un riesgo aceptado
requiere aprobación humana. La evidencia se registra en `evidence.md` y no se
reescribe después de la revisión sin repetirla.

### Candidato congelado

La revisión se hace sobre un commit, hash o referencia reproducible. Si el
candidato cambia, la evidencia y el veredicto dejan de ser válidos.

### Qué busca la revisión

- ¿El cambio cumple todos los requisitos y escenarios?
- ¿Hay comportamiento no especificado?
- ¿Se respetan las reglas de la constitución?
- ¿Hay riesgos de seguridad, datos o concurrencia no tratados?
- ¿La deuda está registrada?
- ¿Los tests prueban lo que dicen probar?

## 5. Checklist de cierre del cambio

- [ ] Capa 1 en verde (todas las puertas).
- [ ] Capa 2 completa (escenarios y RNF verificados).
- [ ] Capa 3 completada (revisión independiente).
- [ ] `evidence.md` completo en Nivel 2+.
- [ ] Desviaciones y deuda en `log.md`.
- [ ] Deltas fusionados en `/spec/specs/`.
- [ ] Cambio movido a `/spec/archive/`.
- [ ] `STATE.md` actualizado.
- [ ] `CHANGELOG.md` actualizado si aplica.

Sin este checklist no hay `MERGED`.

## 6. Hotfix y reconciliación

Un hotfix de emergencia puede saltarse el ciclo, pero no puede saltarse la
reconciliación.

**Plazo máximo: 24–48 horas.**

- [ ] Spec viva actualizada si el comportamiento cambió o faltaba un escenario.
- [ ] Test de regresión automatizado para impedir la recurrencia.
- [ ] ADR si el parche introdujo una decisión técnica relevante.
- [ ] Postmortem breve en `/spec/archive/YYYYMMDD-hotfix-slug/`.
- [ ] `STATE.md` actualizado cerrando el aviso.

## 7. Métricas útiles

No conviertas las métricas en burocracia. Úsalas para detectar problemas:

| Métrica | Qué indica |
|---|---|
| Tiempo de clasificación | Si crece, el método se está volviendo pesado |
| Cambios abiertos por antigüedad | Cambios zombis |
| Tareas sin verificación | Deuda de trazabilidad |
| Escenarios sin test | Deuda de verificación |
| Reaperturas por regresión | Calidad de las specs y los tests |
| Tiempo hasta reconciliar un hotfix | Disciplina de cierre |
| Tamaño medio de `tasks.md` | Cambios demasiado grandes |

### Extracción automática con el Toolkit

Si usas el pack opcional `Toolkit`, puedes calcular estas métricas en modo solo
lectura desde `/spec` sin añadir burocracia manual:

```bash
python packs/toolkit/cli/rsdd.py metrics --spec-dir spec [--max-wip 3]
python packs/toolkit/cli/rsdd.py metrics --spec-dir spec --json --out metrics.json
```

Usa las alertas (por ejemplo, cambios con `>15` tareas, demasiados cambios
activos simultáneos por encima de `--max-wip` o tasa alta de reescalado) para
ajustar el tamaño o la descomposición de los siguientes cambios.

## 8. Antipatrones de verificación

- **Verde falso**: modificar tests de aceptación para que pasen.
- **Revisión de estilo antes de compilar**: gasta tiempo en lo que la máquina ya
  comprueba.
- **Confiar solo en la IA**: los agentes revisores también se equivocan; las
  puertas deterministas son el suelo.
- **Capa 2 decorativa**: escenarios sin prueba ni comprobación manual.
- **Capa 3 complaciente**: el mismo agente que implementó "revisa" su trabajo.
- **Cerrar sin fusionar**: spec desactualizada, método roto.

## 9. Regla de oro

**Primero lo objetivo, después lo subjetivo.** Si la Capa 1 falla, no hay nada
que discutir: hay que corregir.

### Auditoría estática (`rsdd lint`) y paquete de Capa 3 (`rsdd review`)

Para elevar el suelo determinista sin sustituir la revisión independiente:

```bash
python packs/toolkit/cli/rsdd.py detect --root .
python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root . [--baseline spec/lint-baseline.json]
python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change <NNN-slug> --verify-diff-hash
python packs/toolkit/cli/rsdd.py review check-scope <NNN-slug>
python packs/toolkit/cli/rsdd.py review pack <NNN-slug> --out review-pack.md
```

- `rsdd detect` inspecciona el repositorio en modo solo lectura y sugiere las
  puertas de Capa 1 para `spec/CONSTITUTION.md`.
- `rsdd lint` detecta escenarios vacíos/triviales, términos ambiguos sin umbral
  numérico, posibles secretos/credenciales (`SPEC-SECRET-LEAK`/`TEST-SECRET-LEAK`,
  sin imprimir el valor en logs según `INV-04`), avisos de granularidad en
  cambios activos (`CHANGE-TOO-MANY-TASKS` `>15` tareas y `CHANGE-OVERSIZED-DELTA`)
  y tests con verde falso (tautologías o funciones Python sin aserciones vía
  `ast`); en proyectos *brownfield* soporta `--baseline` y `--update-baseline`
  como trinquete estricto.
- `rsdd conformance --verify-diff-hash` recomputa el `sha256` de
  `git diff base..head` para verificar que el candidato congelado en
  `evidence.md` sigue intacto.
- `rsdd review check-scope` valida el diff frente a `allowed_paths`,
  `read_only_contracts`, solo lectura en `spec/archive/` y deriva de spec
  durante implementación (`SPEC-DRIFT-DURING-BUILD`, con escape explícito
  `--allow-spec-drift` para cierre). Tanto `Rutas permitidas` como
  `Contratos de solo lectura` admiten continuaciones multilínea sangradas
  (espacios o tabuladores) siempre que usen comillas invertidas y separadores
  `,`, `.`, `y` o `and`; las continuaciones sin comillas invertidas se ignoran
  de forma intencionada para no confundir prosa con rutas.
- `rsdd review pack` compila un contexto limpio con checklist criterio por
  criterio, 6 preguntas adversariales (incluyendo la **regla de falsabilidad**),
  checklist de seguridad acotada al diff cuando `E >= 1` y plantilla de
  veredicto (`accept`/`revise`/`block`) con *Implementation Repair Brief*
  ejecutable en sesión limpia, pero **no sustituye** el juicio de Capa 3.
- `rsdd_check.py`, `evidence build` y `rsdd conformance` comprueban además que
  cada puerta declarada tenga comando y resultado verificable sin fallo, y que
  `Responsable` y `Revisor` no sean idénticos (`INV-05`).
