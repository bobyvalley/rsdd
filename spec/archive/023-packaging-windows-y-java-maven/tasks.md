<!-- R-SDD · tasks.md · Nivel 2 · 023-packaging-windows-y-java-maven -->

# TASKS — 023-packaging-windows-y-java-maven Empaquetado portable, `python -m rsdd`, soporte Java/Maven y greenfield

Regla: 1 tarea = 1 bloque atómico verificado en verde antes de pasar al siguiente. Ejecutar siempre con `python` del entorno activo sin instalar nada en entornos globales del usuario (usar `venv` temporal para el test del wheel).

- [x] T01  Corregir imports portables (`_import_engine` / `from packs.toolkit.cli import ...` / `from scripts import rsdd_check`) y resolución multi-entorno en `_resolve_repo_root()` y `get_version()` (`site.USER_BASE/share/rsdd`, `sys.prefix/share/rsdd`, `sys.base_prefix/share/rsdd`, `importlib.metadata`) en `packs/toolkit/cli/rsdd.py` y `packs/toolkit/cli/rsdd_engine.py`, con tests unitarios dedicados
      Cubre: [VER-R13]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` en verde incluyendo tests de `_resolve_repo_root` con `USER_BASE` simulado e importación sin `CLI_DIR` en CWD
      Dependencias: Ninguna
      Asignable a: agente-backend
      Estado: DONE

- [x] T02  Crear paquete raíz `rsdd/__init__.py` y `rsdd/__main__.py`, actualizar `pyproject.toml` (`include = ["rsdd", ...]`, `version = "1.13.0"`) y añadir test de humo de wheel en `venv` temporal (ejecutado fuera del repo fuente) validando `python -m rsdd --version`, `init`, `check`, `lint` y `detect`
      Cubre: [VER-R13]
      Verificación: `python -m rsdd --version` y `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` en verde (incluyendo el smoke test de wheel aislado)
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T03  Ampliar `lint_quality` en `packs/toolkit/cli/rsdd_engine.py` para incluir archivos `*IT.java` y `*Tests.java` y detectar métodos `@Test` Java vacíos o sin aserciones (`TEST-NO-ASSERTION`), añadiendo tests unitarios (casos positivos, negativos y sin falsos positivos con `assertThat`/`verify`/`@Test(expected=...)`)
      Cubre: [VER-R13]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` en verde cubriendo `*IT.java`, `*Tests.java` y `@Test` vacío vs válido
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T04  Ampliar `detect_stack` en `packs/toolkit/cli/rsdd_engine.py` para inspeccionar `pom.xml` (Failsafe/Testcontainers → `mvn verify`, ArchUnit → puerta `Arquitectura`, Checkstyle/SpotBugs/Spotless → `Lint`, respetando `mvn` vs `./mvnw`) y añadir tests unitarios manteniendo compatibilidad con los tests existentes
      Cubre: [VER-R13]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` en verde cubriendo `pom.xml` mínimo, `pom.xml` con Failsafe+ArchUnit+Checkstyle sin `mvnw`, y `pom.xml` con `mvnw`
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T05  Implementar soporte *greenfield* retrocompatible en `check_living_specs` de `scripts/rsdd_check.py` (evitar `WARN` de falta de specs vivas cuando `spec/archive/` esté vacío y exista al menos un cambio activo con deltas `ADDED` en `specs/*/spec.md`) y añadir tests unitarios en `scripts/test_rsdd_check.py`
      Cubre: [VER-R13]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py" -v` en verde probando greenfield con delta `ADDED` (`exit=0` en `--strict`) y repo sin cambios activos (`WARN` preservado)
      Dependencias: Ninguna
      Asignable a: agente-backend
      Estado: DONE

- [x] T06  Añadir el step de smoke test de instalación de wheel en `venv` limpio a `.github/workflows/rsdd.yml` y actualizar `VERSION` (`1.13.0`), `CHANGELOG.md`, `README.md` y `README.en.md` de forma coherente
      Cubre: [VER-R13]
      Verificación: comprobación de sintaxis YAML y coherencia de `VERSION == pyproject.toml == README.md == CHANGELOG.md`
      Dependencias: [T02, T03, T04, T05]
      Asignable a: agente-backend
      Estado: DONE

- [x] T07  Ejecutar todas las puertas Capa 1 completas del repositorio R-SDD (unittest `scripts`, `packs/toolkit/cli`, `contracts/conformance`, `examples/todo-api`, `rsdd_check --strict --check-links`, `rsdd lint`, `state sync --check`, `review check-scope`), rellenar resultados reales en `evidence.md` y congelar candidato para `rsdd-review`
      Cubre: [VER-R13]
      Verificación: todas las puertas de `.github/workflows/rsdd.yml` y `review check-scope 023-packaging-windows-y-java-maven` devuelven `exit=0`
      Dependencias: [T06]
      Asignable a: agente-testing
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada en sesión limpia)
- [x] `evidence.md` completo
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/verificacion/spec.md`
- [x] Carpeta movida a `/spec/archive/023-packaging-windows-y-java-maven`
- [x] `STATE.md` actualizado
