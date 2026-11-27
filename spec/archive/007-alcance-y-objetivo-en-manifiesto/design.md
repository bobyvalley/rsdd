# DESIGN — [007-alcance-y-objetivo-en-manifiesto] Alcance y objetivo en manifiesto ejecutable

## 1. Enfoque técnico elegido

Extensión aditiva y retrocompatible (`1.0` → `1.1`) en `export_change_manifest`:
- `objective` se extrae de `## 1. Por qué` de `proposal.md`.
- `scope.allowed_paths` y `scope.read_only_contracts` se extraen mediante un
  helper `_extract_path_list` tolerante a backticks o comas, ignorando valores
  placeholder (`Ninguna restricción`, `Ninguno`, `Lista de rutas...`).

## 2. Alternativas descartadas

- **Archivo lateral `scope.yaml`**: crearía doble fuente de verdad y requeriría
  PyYAML o parser propio. Descartada.

## 3. Puertos, adaptadores y contratos

- `contracts/change-manifest.v1.md` pasa a `1.1.0` (`schema_version: "1.1"`).

## 4. Modelo de datos, migraciones e idempotencia

- 100% retrocompatible: propuestas sin los nuevos campos producen `[]`.

## 5. Seguridad, privacidad y observabilidad

- Permite a runtimes externos hacer cumplir `AGT-R04` sin parsers ad-hoc.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir `_extract_path_list` y volver a `schema_version: "1.0"`.
