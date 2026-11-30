<!-- R-SDD — Diseño 018 — Nivel 2 -->

# DESIGN — 018-ratchet-detect-y-diff-hash

## 1. Enfoque de diseño

### 1.1 Trinquete en `rsdd lint` (`--baseline` / `--update-baseline`)

- Huella estable sin número de línea: `f"{code}|{file}|{detail}"`.
- Comparación por multiplicidad (`collections.Counter`) para detectar duplicaciones dentro del mismo archivo sin romper al mover líneas.
- `--baseline <ruta>`: `exit 2` si el archivo falta o es inválido, `exit 0` si no hay hallazgos nuevos relevantes, `exit 1` si hay hallazgos nuevos.
- `--update-baseline <ruta>`: crea si no existe; si existe, solo sobrescribe cuando `new == 0` (trinquete estricto: nunca sube deuda).

### 1.2 Detección de stack en solo lectura (`rsdd detect`)

- Inspección pura de archivos en `root` (sin subprocesos ni red) para Python, Node/TS, Java (Maven/Gradle), Go, Rust, linters y CI, emitiendo JSON (`detect_version: "1.0"`) o tabla Markdown lista para `spec/CONSTITUTION.md`.

### 1.3 Verificación de huella (`rsdd conformance --verify-diff-hash`)

- Opcional y retrocompatible: cuando `--verify-diff-hash` está activo, extrae `sha256:<hex>` y `git diff <base>..<head>` de `## 2. Candidato congelado`, recomputa `_compute_diff_hash(root, base, head)` y falla si falta o difiere.
