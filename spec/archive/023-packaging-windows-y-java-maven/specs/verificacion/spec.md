<!-- R-SDD · Delta de spec · Cambio 023-packaging-windows-y-java-maven sobre dominio: verificacion -->

# DELTA DE SPEC — Cambio 023-packaging-windows-y-java-maven sobre dominio: verificacion

Spec viva base: `/spec/specs/verificacion/spec.md`

## ADDED (requisitos y RNF nuevos)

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

## Reglas

- Al cerrar el cambio en Paso 9, `VER-R13` se fusiona en `/spec/specs/verificacion/spec.md`.
