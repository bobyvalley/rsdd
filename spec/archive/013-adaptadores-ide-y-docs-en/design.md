# DESIGN — [013-adaptadores-ide-y-docs-en] Adaptadores ligeros para IDEs/agentes y documentación en inglés

## 1. Enfoque técnico elegido

1. **Adaptadores mínimos en `packs/toolkit/adapters/`**: cada adaptador ocupa
   menos de 45 líneas y remite siempre a `AGENTS.md`, `spec/CONSTITUTION.md` y
   `spec/STATE.md` sin duplicar normativa ni acoplar `Core`.
2. **Instalación en `rsdd init --adapter`**: diccionario `ADAPTER_SPECS` con
   las 4 rutas fuente/destino y expansión determinista de `"all"`, reutilizando
   `_copy_if_needed` (respeta archivos existentes salvo `--force`).
3. **Empaquetado**: incluir los 4 adaptadores bajo `[tool.setuptools.data-files]`
   en `pyproject.toml`.
4. **Documentación internacional**: añadir `docs/en/05-brownfield-and-migration.md`
   y `docs/en/06-concurrency-metrics-and-ide-adapters.md` manteniendo español
   como fuente normativa única (`ADR-0002`).

## 2. Alternativas descartadas

- Duplicar toda la constitución en cada adaptador: crearía múltiples fuentes
  de verdad. Descartada.

## 3. Puertos, adaptadores y contratos

- Flag aditivo `--adapter` en `rsdd init`.

## 4. Modelo de datos, migraciones e idempotencia

- `_copy_if_needed` es idempotente y no sobrescribe sin `--force`.

## 5. Seguridad, privacidad y observabilidad

- Adaptadores estáticos en Markdown sin ejecución ni dependencias externas.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
