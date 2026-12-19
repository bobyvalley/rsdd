<!-- R-SDD · Plantilla: proposal.md · Nivel: 2 · Listo para Paso 7 -->

# PROPOSAL — 023-packaging-windows-y-java-maven Empaquetado portable multi-entorno (Windows/venv/PyPI), módulo `python -m rsdd`, soporte Java/Maven y validación greenfield

Autor: Roberto Lavalle | Fecha: 2026-12-19 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Al instalar `rsdd-cli 1.12.0` vía `pip` en Windows (`--user`, `venv` o `pipx`) y aplicarlo sobre un proyecto real **Java 25 + Spring Boot 4 + Maven (`mvn`)**, aparecieron dos fallos críticos de empaquetado y cuatro fricciones prácticas:

1. Ejecutar `rsdd lint`, `rsdd detect`, `rsdd state sync`, `rsdd change ready-check` o `rsdd review` desde el paquete instalado falla con `ModuleNotFoundError: No module named 'rsdd_engine'`.
2. En instalaciones `--user` o entornos aislados multi-Python en Windows, `rsdd --version` cae al fallback `1.0.0` y `rsdd init` falla al no localizar `templates/` ni `VERSION` dentro de `share/rsdd` (`site.USER_BASE` / `package-data`).
3. Cuando `Scripts/` del entorno Python no está en el `PATH`, no existe un punto de entrada corto `python -m rsdd`.
4. `rsdd lint` solo inspecciona `*Test.java` (omitiendo `*IT.java` de Maven Failsafe y `*Tests.java`) y no avisa sobre métodos `@Test` Java vacíos sin aserciones.
5. `rsdd detect` sobre `pom.xml` sugiere siempre solo `mvn test`, sin detectar `maven-failsafe-plugin`/Testcontainers (`mvn verify`), ArchUnit, plugins de lint JVM ni respetar `mvn` frente a `./mvnw`.
6. En proyectos *greenfield* recién inicializados con un cambio Nivel 2 activo (deltas `ADDED`) antes del primer `change archive`, `rsdd check --strict` falla por `WARN: No hay specs vivas`.

## 2. Qué cambia

- Corregir imports en `packs/toolkit/cli/rsdd.py` y `packs/toolkit/cli/rsdd_engine.py` para funcionar de forma idéntica tanto ejecutados como script desde el repo como instalados en cualquier wheel (`venv`, `--user`, `pipx`, `uv`).
- Corregir `_resolve_repo_root()` y `get_version()` en `packs/toolkit/cli/rsdd.py` (soportando `site.USER_BASE/share/rsdd`, `sys.prefix/share/rsdd`, `sys.base_prefix/share/rsdd`, `importlib.metadata` y datos empaquetados dentro del wheel).
- Añadir el paquete ligero `rsdd/__init__.py` y `rsdd/__main__.py` en `pyproject.toml` para habilitar `python -m rsdd ...` en cualquier entorno Python sin modificar el `PATH`.
- Añadir un *smoke test* automatizado de instalación de wheel en entorno aislado (usando `venv` temporal) en tests y en `.github/workflows/rsdd.yml`.
- Ampliar `lint_quality` en `packs/toolkit/cli/rsdd_engine.py` para incluir `*IT.java` y `*Tests.java`, y detectar métodos `@Test` Java vacíos o sin aserciones básicas (`TEST-NO-ASSERTION`).
- Ampliar `detect_stack` en `packs/toolkit/cli/rsdd_engine.py` para inspeccionar `pom.xml` (sugiriendo `mvn verify` si existe Failsafe/Testcontainers, puerta de Arquitectura si existe ArchUnit, linters Checkstyle/SpotBugs/Spotless, y respetando `mvn` vs `./mvnw`).
- Mejorar `check_living_specs` en `scripts/rsdd_check.py` para no emitir `WARN` bloqueante en repos *greenfield* cuando `spec/archive/` esté vacío y exista al menos un cambio activo en `spec/changes/` con deltas `ADDED` en `specs/*/spec.md`.
- Actualizar `VERSION` (`1.13.0`), `pyproject.toml`, `CHANGELOG.md`, `README.md` y `README.en.md` de forma coherente.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Afecta a empaquetado (`pyproject.toml`, `rsdd/`), CLI (`rsdd.py`, `rsdd_engine.py`), validador (`rsdd_check.py`), CI y docs |
| B. Reversibilidad | 1 | Cambios aditivos y correcciones retrocompatibles en CLI, validador y paquete PyPI |
| C. Incertidumbre | 0 | Causas raíz reproducidas y soluciones exactas especificadas en `design.md` |
| D. Personas | 1 | Beneficia a cualquier usuario/agente que instale `rsdd-cli` en múltiples entornos Python/JDK |
| E. Exposición | 1 | Impacta al paquete público PyPI `rsdd-cli` y a puertas deterministas (`check`, `lint`, `detect`) |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `spec/specs/verificacion/spec.md`.
- Padre (opcional): Ninguno.
- Contratos públicos afectados: Ninguno (todas las salidas JSON y CLI existentes permanecen retrocompatibles).
- Riesgo global: Medio.
- Reversibilidad: Parcial.
- Rutas permitidas (opcional): `pyproject.toml`, `VERSION`, `CHANGELOG.md`, `README.md`, `README.en.md`, `rsdd/**`, `packs/toolkit/cli/**`, `scripts/**`, `.github/workflows/rsdd.yml`, `docs/**`, `spec/changes/023-packaging-windows-y-java-maven/tasks.md`, `spec/changes/023-packaging-windows-y-java-maven/log.md`, `spec/changes/023-packaging-windows-y-java-maven/evidence.md`.
- Contratos de solo lectura (opcional): `contracts/**`, `spec/CONSTITUTION.md`, `spec/specs/**`, `spec/archive/**`, `spec/changes/023-packaging-windows-y-java-maven/proposal.md`, `spec/changes/023-packaging-windows-y-java-maven/design.md`, `spec/changes/023-packaging-windows-y-java-maven/specs/**`.
- Red (opcional): `none`.
- Comandos permitidos (opcional): `python`, `pip`, `git`.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R13] Escenario: instalación portable del wheel y ejecución vía `rsdd` y `python -m rsdd`
  - Given un wheel de `rsdd-cli` construido desde el repositorio e instalado en un entorno `venv` temporal limpio fuera del árbol fuente
  - When se ejecutan `python -m rsdd --version`, `python -m rsdd init --target <tmp> --profile standard`, `python -m rsdd check`, `python -m rsdd lint` y `python -m rsdd detect`
  - Then todos los comandos devuelven código `0`, `--version` coincide con `VERSION` y `init` copia las plantillas sin `ModuleNotFoundError` ni errores de ruta

- [VER-R13] Escenario: resolución de recursos en instalaciones `--user` de Windows/POSIX
  - Given un entorno donde `VERSION` y `templates/` residen bajo `site.USER_BASE/share/rsdd` o dentro del paquete instalado y no junto al código fuente
  - When se invocan `_resolve_repo_root()` y `get_version()`
  - Then resuelven correctamente la ruta de plantillas y la versión vigente sin caer al fallback `1.0.0`

- [VER-R13] Escenario: auditoría `rsdd lint` sobre tests Java `*IT.java`, `*Tests.java` y `@Test` vacíos
  - Given un repositorio con `OrderIT.java` (con una aserción tautológica `assertTrue(true)`) y `EmptyTests.java` (con un método `@Test` vacío sin aserciones)
  - When se ejecuta `rsdd lint`
  - Then reporta `TEST-TAUTOLOGY` (`HIGH`) en `OrderIT.java` y `TEST-NO-ASSERTION` (`MEDIUM`) en `EmptyTests.java`

- [VER-R13] Escenario: detección enriquecida de proyectos Java/Maven en `rsdd detect`
  - Given un repositorio con `pom.xml` que declara `maven-failsafe-plugin` (o `testcontainers`), `archunit` y `checkstyle`, sin archivo `mvnw`
  - When se ejecuta `rsdd detect --root <repo> --json`
  - Then sugiere `mvn verify` para integración/tests, puerta de `Arquitectura` para ArchUnit y puerta de `Lint` sin sugerir `./mvnw`

- [VER-R13] Escenario: validación `rsdd check --strict` en repositorio greenfield antes del primer archive
  - Given un repositorio nuevo sin archivos en `spec/specs/*/spec.md` y sin cambios archivados en `spec/archive/`, pero con un cambio Nivel 2 activo en `spec/changes/` que contiene deltas `ADDED` en `specs/*/spec.md`
  - When se ejecuta `rsdd_check.py --spec-dir spec --strict`
  - Then devuelve código `0` con `0` avisos por ausencia de specs vivas; y si no existe ningún cambio activo con deltas `ADDED`, mantiene el aviso `WARN` original

- RNF del cambio: `0` dependencias externas Python (`ADR-0004`); todos los tests existentes en `scripts/`, `packs/toolkit/cli/`, `contracts/conformance/` y `examples/todo-api/` permanecen al 100 % en verde; el *smoke test* del wheel usa un directorio temporal sin modificar el entorno global del usuario.

## 6. Fuera de alcance de este cambio

- Parseo AST completo de Java/TypeScript (se mantienen reglas ligeras y deterministas en stdlib sin dependencias externas).
- Publicación automática en PyPI durante la implementación local (se gestiona por tag/workflow `publish-pypi.yml` cuando Roberto decida liberar).
- Cambios en `packs/studio/` o en contratos `change-manifest.v1` / `evidence-input.v1`.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

Ninguna.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-12-19 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`; el nivel nunca baja.
