<!-- R-SDD · design.md · Nivel 2 · 023-packaging-windows-y-java-maven -->

# DESIGN — 023-packaging-windows-y-java-maven Empaquetado portable multi-entorno, `python -m rsdd`, soporte Java/Maven y greenfield

## 1. Enfoque técnico elegido

Mantener **cero dependencias externas Python** (`ADR-0004`) y asegurar compatibilidad 100 % tanto en ejecución desde clon Git como instalado como wheel en cualquier entorno aislado (`venv`, `pipx`, `uv`, `pip install --user` en Windows/Linux/macOS):

### 1.1 Resolución portable de imports (`rsdd.py` y `rsdd_engine.py`)
- En `packs/toolkit/cli/rsdd.py`:
  - Asegurar que `CLI_DIR` (`Path(__file__).resolve().parent`) y `SCRIPTS_DIR` se resuelven con seguridad.
  - Crear un helper `_import_engine()`:
    ```python
    def _import_engine():
        try:
            from packs.toolkit.cli import rsdd_engine
            return rsdd_engine
        except ImportError:
            if str(CLI_DIR) not in sys.path:
                sys.path.insert(0, str(CLI_DIR))
            import rsdd_engine
            return rsdd_engine
    ```
  - Sustituir todos los `import rsdd_engine` dispersos en `main()` por `rsdd_engine = _import_engine()`.
  - Para `rsdd_check`: intentar `from scripts import rsdd_check` y como fallback insertar `SCRIPTS_DIR` en `sys.path` e importar `rsdd_check`.
- En `packs/toolkit/cli/rsdd_engine.py`:
  - Cargar `rsdd` intentando `from packs.toolkit.cli import rsdd` antes del fallback `import rsdd`, evitando doble carga de módulos cuando se invoca vía `python -m rsdd` o console script `rsdd`.
  - Cargar `rsdd_check` igual (`from scripts import rsdd_check` con fallback a `SCRIPTS_DIR`).

### 1.2 Resolución portable de recursos (`VERSION`, `templates/`, `adapters/`, `skills/`)
- En `packs/toolkit/cli/rsdd.py`, importar `site` y `importlib.metadata` (stdlib Python 3.10+).
- Mejorar `_resolve_repo_root()` para evaluar en orden las raíces candidatas donde exista `(candidate / "templates").is_dir()`:
  1. `CLI_DIR.parents[2]` (árbol de desarrollo o `package-data` en raíz del paquete).
  2. `CLI_DIR.parents[2] / "rsdd" / "_data"` (si se incluyen recursos como package-data dentro del paquete `rsdd`, lo cual garantiza funcionamiento en **cualquier** wheel, `zipapp`, `pipx`, `venv` o `--user` sin depender del destino variable de `data-files`!).
  3. `Path(sys.prefix) / "share" / "rsdd"` (instalación global o en `venv`).
  4. `Path(site.USER_BASE) / "share" / "rsdd"` si `site.USER_BASE` está definido (instalación `pip install --user` en Windows/POSIX).
  5. `Path(sys.base_prefix) / "share" / "rsdd"`.
- Mejorar `get_version()`:
  1. Buscar `VERSION` en `_resolve_repo_root() / "VERSION"`, `Path(sys.prefix) / "share" / "rsdd" / "VERSION"` y `Path(site.USER_BASE) / "share" / "rsdd" / "VERSION"`.
  2. Fallback a `importlib.metadata.version("rsdd-cli")` antes de devolver `"1.0.0"`.
- **Nota sobre `pyproject.toml`**:
  - Mantener `[tool.setuptools.data-files]` por retrocompatibilidad **y** asegurar que `rsdd/__init__.py` y `rsdd/__main__.py` están incluidos en `[tool.setuptools.packages.find] include = ["rsdd", "scripts", "packs", "packs.toolkit", "packs.toolkit.cli", "packs.studio"]`.
  - Comprobar que `pip install --no-build-isolation --no-deps .` en un `venv` temporal copia `share/rsdd/{VERSION,templates,packs/...}` dentro de `<venv>/share/rsdd` y que `_resolve_repo_root()` lo encuentra siempre (tanto en `venv` como en `--user`).

### 1.3 Punto de entrada `python -m rsdd`
- Crear `rsdd/__init__.py` (reexporta `main` y `__version__` de `packs.toolkit.cli.rsdd`).
- Crear `rsdd/__main__.py`:
  ```python
  from __future__ import annotations
  import sys
  from packs.toolkit.cli.rsdd import main

  if __name__ == "__main__":
      sys.exit(main())
  ```
- Ventaja para entornos multi-Python en Windows: `python -m rsdd ...` siempre ejecuta el `rsdd` del intérprete/entorno Python activo sin depender del `PATH`.

### 1.4 Mejora de `rsdd lint` para Java / JUnit 5 (`packs/toolkit/cli/rsdd_engine.py`)
- Ampliar la detección de archivos de test JVM en `lint_quality`:
  - `is_java_test = name.endswith(("Test.java", "Tests.java", "IT.java"))`
  - `is_js_ts_test = name.endswith((".test.ts", ".test.js", ".spec.ts", ".spec.js"))`
- En archivos `is_java_test`, además de `TEST-SECRET-LEAK`, `TEST-TAUTOLOGY` y `@Disabled` sin motivo (`TEST-SKIP-NO-REASON`), añadir una detección ligera y determinista de métodos `@Test` vacíos o sin llamadas de aserción:
  - Localizar bloques anotados con `@Test` seguidos de la firma del método y cuerpo `{ ... }` (contando llaves balanceadas ignorando comentarios de línea `//`).
  - Si el cuerpo no contiene ninguna llamada/palabra clave de verificación (`assert`, `verify(`, `expect(`, `fail(`, `should`, `check`, `andExpect`, `expectStatus`, `expectBody`, `then(`), emitir `TEST-NO-ASSERTION` (`MEDIUM`) en la línea de la firma del método.
  - Excluir `@Test(expected = ...)` para evitar falsos positivos en JUnit 4.

### 1.5 Mejora de `rsdd detect` para Java / Maven (`packs/toolkit/cli/rsdd_engine.py`)
- Cuando exista `pom.xml`:
  - Leer su texto (`errors="replace"`).
  - Determinar el binario Maven: usar `"mvn"` por defecto; solo usar `"./mvnw"` si existe `(root / "mvnw").is_file()` o `(root / "mvnw.cmd").is_file()` (respetando proyectos que prohíben wrapper).
  - Si `pom.xml` menciona `maven-failsafe-plugin` o `testcontainers`, añadir puerta `Tests` = `f"{mvn_cmd} test"` y `Integración` = `f"{mvn_cmd} verify"`; en caso contrario mantener `Tests` = `f"{mvn_cmd} test"`.
  - Si `pom.xml` menciona `archunit`, añadir puerta `Arquitectura` = `f"{mvn_cmd} test"` (o nota ArchUnit).
  - Si `pom.xml` menciona `maven-checkstyle-plugin` → linter `checkstyle` y puerta `Lint` = `f"{mvn_cmd} checkstyle:check"`.
  - Si `pom.xml` menciona `spotbugs-maven-plugin` → linter `spotbugs` y puerta `Lint` = `f"{mvn_cmd} spotbugs:check"`.
  - Si `pom.xml` menciona `spotless-maven-plugin` → linter `spotless` y puerta `Lint` = `f"{mvn_cmd} spotless:check"`.
  - Mantener 100 % compatible el test existente `test_detect_stack_identifies_python_node_java_and_ci` (donde un `pom.xml` minimalista sigue devolviendo `stacks=["java-maven"]`, `package_managers=["maven"]` y gate `Tests` = `mvn test`).

### 1.6 Soporte *greenfield* en `scripts/rsdd_check.py`
- Añadir helper `_is_greenfield_with_active_deltas(spec_dir: Path) -> bool`:
  - Comprueba que `spec/archive/` no tiene cambios cerrados (directorios no ocultos y que no empiecen por `_`) **Y** que en `spec/changes/` existe al menos un cambio con `proposal.md` y al menos un archivo `specs/*/spec.md` con IDs en `ADDED`.
- En `check_living_specs(spec_dir, report)`:
  - Si `not domain_specs`: si `_is_greenfield_with_active_deltas(spec_dir)` es `True`, **no** añadir `WARN` (permitiendo que `--strict` pase limpiamente antes del primer `change archive`). Si es `False`, mantener exactamente el `WARN: No hay specs vivas en spec/specs/*/spec.md` existente (100 % retrocompatible).

### 1.7 Smoke test de empaquetado en CI (`.github/workflows/rsdd.yml`)
- Añadir un step `Test wheel installation in clean venv` que cree un `venv` temporal en `/tmp/rsdd-wheel-venv`, instale el paquete con `pip install --no-build-isolation --no-deps .`, cambie a `/tmp/rsdd-wheel-smoke` (fuera del repo fuente para garantizar que no importa del CWD) y ejecute:
  - `python -m rsdd --version` (verificando coincidencia con `VERSION`)
  - `rsdd init --target /tmp/rsdd-wheel-smoke --profile standard`
  - `python -m rsdd check --spec-dir spec --root .`
  - `python -m rsdd lint --spec-dir spec --root .`
  - `python -m rsdd detect --root .`

## 2. Alternativas descartadas

- **Usar `importlib.resources` moviendo todos los archivos de `templates/` fuera de la raíz del repo**: rompería rutas documentadas en `README.md`, `scripts/init-rsdd.sh`, `scripts/init-rsdd.ps1` y enlaces históricos; mejorar `_resolve_repo_root()` + probar el wheel en CI preserva la estructura simple del repo y resuelve `--user`/`venv`/`pipx`.
- **Añadir dependencias externas (`javalang`, `tree-sitter`, `tomli`)**: prohibido por `ADR-0004` (cero dependencias externas).

## 3. Puertos, adaptadores y contratos

- Sin cambios disruptivos en contratos JSON (`change-manifest.v1`, `evidence-input.v1`, `runtime-conformance.md`).
- Nueva entrada CLI aditiva: `python -m rsdd` delegando en `packs.toolkit.cli.rsdd:main`.

## 4. Modelo de datos, migraciones e idempotencia

- No aplica (herramienta CLI sin base de datos).

## 5. Seguridad, privacidad y observabilidad

- Los tests de wheel y `init` operan exclusivamente sobre `tempfile.TemporaryDirectory()` y nunca modifican el entorno global del usuario.
- Se mantiene el escaneo `TEST-SECRET-LEAK` extendido ahora también a `*IT.java` y `*Tests.java`.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- **Riesgo principal**: falsos positivos en `TEST-NO-ASSERTION` para tests Java que usan utilidades helper propias para aserciones. **Mitigación**: incluir lista razonable de verbos estándar (`assert`, `verify`, `expect`, `fail`, `should`, `check`, `andExpect`, `then`) y marcar severidad `MEDIUM` (no bloqueante salvo `--strict`, compatible con `--baseline`).
- **Rollback**: revertir los commits del cambio `023` en Git.

## 7. Impacto en la constitución

- Ninguno. Refuerza `ADR-0004` (cero dependencias) y la portabilidad real de Capa 1 en Windows y proyectos Java/Maven.
