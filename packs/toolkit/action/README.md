# R-SDD GitHub Action (`packs/toolkit/action`)

Composite Action reutilizable (sin dependencias de Node.js ni Docker) que
ejecuta el validador determinista `scripts/rsdd_check.py` en CI.

## Inputs

| Input | Por defecto | Descripción |
|---|---|---|
| `spec-dir` | `spec` | Directorio `/spec` a validar |
| `root` | `.` | Raíz del proyecto para validar `AGENTS.md` y enlaces |
| `strict` | `false` | Trata avisos como errores (`"true"` / `"false"`) |
| `check-links` | `false` | Comprueba enlaces relativos entre `.md` (`"true"` / `"false"`) |
| `python-version` | `3.12` | Versión de Python usada en el runner |

## Uso en un repositorio que adopta R-SDD

### Mínimo

```yaml
- uses: actions/checkout@v4
- uses: bobyvalley/rsdd/packs/toolkit/action@v0.4.0
```

### Estricto con comprobación de enlaces

```yaml
- uses: actions/checkout@v4
- uses: bobyvalley/rsdd/packs/toolkit/action@v0.4.0
  with:
    spec-dir: spec
    strict: "true"
    check-links: "true"
```

## Degradación limpia

Si prefieres no depender de esta Action, sustitúyela en tu workflow por:

```bash
python scripts/rsdd_check.py --spec-dir spec --strict --check-links
```
