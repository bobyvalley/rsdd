<!-- R-SDD · proposal.md · Nivel: 2 · 025-listas-multilinea-proposal -->

# PROPOSAL — 025-listas-multilinea-proposal Listas de rutas y comandos multilínea en proposal.md (v1.14.1)

Autor: Roberto Lavalle / Agente Planificador | Fecha: 2026-12-29 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

En `v1.14.0`, `_extract_path_list()` en `packs/toolkit/cli/rsdd_engine.py` solo
lee listas en la misma línea de la etiqueta o mediante sub-viñetas (`  - \`...\``).
Cuando un `proposal.md` divide una lista en varias líneas sangradas con comillas
invertidas sin guion —por ejemplo, una viñeta de rutas permitidas con
`` `src/a/**`, `` en la primera línea y `` `src/b/**`, `` y `` `tests/**`. `` en
líneas siguientes sangradas—, `rsdd change export` devuelve únicamente
`["src/a/**"]` y descarta silenciosamente las líneas siguientes. Como
`_extract_path_list()` también lee `Contratos de solo lectura` y
`Comandos permitidos`:

- En `Rutas permitidas`, provoca falsos rechazos `OUT-OF-SCOPE` en
  `rsdd review check-scope`.
- En `Contratos de solo lectura`, perder líneas de continuación deja ficheros
  críticos sin protección frente a `CONTRACT-READONLY`.
- En `Comandos permitidos`, exporta permisos de sandbox incompletos en
  `permissions.allowed_commands`.

## 2. Qué cambia

- `packs/toolkit/cli/rsdd_engine.py`:
  - Actualizar `_extract_path_list()` para aceptar líneas de continuación
    sangradas que contengan únicamente valores entre comillas invertidas y
    separadores permitidos (`,`, `.`, `y`, `and`), respetando jerarquía de
    sangría (espacios y tabuladores), estado `unrestricted`, líneas en blanco y
    cortes por texto libre.
  - Extraer helpers `_indent_width()`, `_is_unrestricted()` (reutilizado en
    `_parse_tokens()` sin cambiar su comportamiento) y
    `_is_continuation_path_line()`.
- `packs/toolkit/cli/test_rsdd_engine.py`:
  - Añadir 13 tests unitarios para los casos de extracción multilínea y guardas
    negativas, más pruebas extremo a extremo con `export_change_manifest()` y
    `check_diff_scope()` (cubriendo `allowed_paths` y `read_only_contracts`).
- `contracts/change-manifest.v1.md`, `docs/05-verificacion.md` y
  `docs/06-agentes.md`:
  - Documentar el soporte de continuaciones sangradas con comillas invertidas
    para `Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos`,
    y explicitar que las continuaciones sin comillas invertidas no se leen de
    forma intencionada.
- `VERSION`, `pyproject.toml` y `CHANGELOG.md`:
  - Subir la versión de parche a `1.14.1`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Un solo dominio (`verificacion`) + motor CLI, tests y documentación |
| B. Reversibilidad | 0 | Corrección acotada en Python, tests y Markdown, 100 % reversible |
| C. Incertidumbre | 0 | Causa raíz localizada, solución de referencia y casos de prueba cerrados |
| D. Personas | 2 | Afecta a todos los usuarios y agentes que ejecuten `rsdd-cli` v1.14.1 |
| E. Exposición | 2 | Protección de `Contratos de solo lectura` (`CONTRACT-READONLY`) y permisos de sandbox (`Comandos permitidos`) |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (E=2) |

## 4. Impacto y riesgo

- Dominios afectados: [`spec/specs/verificacion/spec.md`].
- Contratos públicos afectados: Precisión documental en `contracts/change-manifest.v1.md` sin alterar `schema_version` (`1.2`).
- Riesgo global: Medio (afecta al control de alcance `allowed_paths`, a la protección `read_only_contracts` y a `permissions.allowed_commands`).
- Reversibilidad: Total.
- Rutas permitidas (opcional): `packs/toolkit/cli/rsdd_engine.py`, `packs/toolkit/cli/test_rsdd_engine.py`, `contracts/change-manifest.v1.md`, `docs/05-verificacion.md`, `docs/06-agentes.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `spec/changes/025-listas-multilinea-proposal/tasks.md`, `spec/changes/025-listas-multilinea-proposal/log.md`, `spec/changes/025-listas-multilinea-proposal/evidence.md`, `spec/STATE.md`
- Contratos de solo lectura (opcional): `spec/CONSTITUTION.md`, `spec/specs/**`, `spec/archive/**`, `templates/**`, `scripts/rsdd_check.py`, `spec/changes/025-listas-multilinea-proposal/proposal.md`, `spec/changes/025-listas-multilinea-proposal/design.md`, `spec/changes/025-listas-multilinea-proposal/specs/**`
- Red (opcional): none
- Comandos permitidos (opcional): `python`, `git`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R15] Escenario: Lectura de continuaciones multilínea con comillas invertidas en los tres campos
  - Given un `proposal.md` con listas repartidas en varias líneas sangradas con espacios o tabuladores, conectores `,`, `.`, `y` o `and`, etiqueta vacía o sub-viñetas con continuación en `Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos`
  - When se invoca `_extract_path_list()` o `export_change_manifest()`
  - Then devuelve 100 % de los valores declarados en orden y sin duplicados

- [VER-R15] Escenario: Guardas negativas y exclusión intencionada de prosa o continuaciones sin backticks
  - Given un `proposal.md` con líneas de prosa intermedia, texto sin comillas invertidas, líneas vacías, falta de sangría, igual sangría que una sub-viñeta o declaración `Ninguna restricción`
  - When se invoca `_extract_path_list()`
  - Then detiene la continuación al encontrar cortes o prosa, devuelve `[]` ante `Ninguna restricción` y solo reanuda si aparece una sub-viñeta (`- \`...\``) válida

- [VER-R15] Escenario: Control de alcance y protección de contratos de solo lectura extremo a extremo
  - Given un cambio cuyo `proposal.md` declara `Rutas permitidas` (`src/a/**`, `src/b/**`, `tests/**`) y `Contratos de solo lectura` (`contracts/a.md`, `contracts/b.md`) en líneas sangradas de continuación
  - When se ejecutan `export_change_manifest()` y `check_diff_scope()`
  - Then el manifiesto incluye todas las rutas y contratos, `check_diff_scope` acepta cambios en `src/b/`, rechaza rutas fuera de alcance con `OUT-OF-SCOPE` y bloquea `contracts/b.md` con `CONTRACT-READONLY`

- [VER-R15] Escenario: Documentación del formato multilínea y parche `v1.14.1`
  - Given los documentos `contracts/change-manifest.v1.md`, `docs/05-verificacion.md`, `docs/06-agentes.md`, `VERSION`, `pyproject.toml` y `CHANGELOG.md`
  - When se consulta el contrato, la documentación y `rsdd --version`
  - Then el formato multilínea con backticks y la exclusión de continuaciones sin backticks quedan documentados, `schema_version` permanece en `"1.2"` y `rsdd --version` devuelve `rsdd 1.14.1`

- RNF del cambio: `0` dependencias externas añadidas; `0` tests existentes eliminados o debilitados; `100 %` de las suites `unittest`, `rsdd_check.py --strict --check-links`, `rsdd lint` y `git diff --check` en verde (`exit=0`).

## 6. Fuera de alcance de este cambio

- Soportar líneas de continuación sin comillas invertidas (se descartan de forma intencionada para evitar absorber prosa).
- Cambiar `schema_version` (`1.2`) de `change-manifest.v1` o añadir dependencias externas.
- Modificar `templates/proposal.md`, scripts inicializadores o cambios ya archivados en `spec/archive/`.
- Actualizar menciones históricas de versiones previas desfasadas en `README.md`/`README.en.md` (`v1.13.0`) o `Fase actual (ROADMAP)` en `spec/STATE.md` (`v1.12.0`).
- Ejecutar `git commit`, `git push`, `git tag` o publicación en PyPI.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

Ninguna. El comportamiento esperado, la solución de referencia, los 13 casos unitarios y los límites están cerrados.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-12-29 | Nivel: 2.
