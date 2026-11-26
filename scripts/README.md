# Scripts

Herramientas de apoyo de R-SDD. No son obligatorias para aplicar el método, pero
reducen el trabajo manual y añaden una puerta determinista.

## Inicializadores

### PowerShell

```powershell
.\scripts\init-rsdd.ps1 -Target C:\ruta\a\tu-proyecto -Profile standard
```

Parámetros:

- `-Target`: carpeta destino (se crea si no existe). Por defecto, `.`.
- `-Profile`: `minimal`, `standard` o `full`.
- `-Force`: sobrescribe archivos existentes. Sin este flag, omite los que ya
  existen.

### bash

```bash
./scripts/init-rsdd.sh /ruta/a/tu-proyecto standard
./scripts/init-rsdd.sh /ruta/a/tu-proyecto full --force
```

## Validador

```bash
python scripts/rsdd_check.py --spec-dir spec --strict
python scripts/rsdd_check.py --spec-dir examples/minimal/spec
```

Comprueba:

- archivos base (`CONSTITUTION.md`, `PROJECT.md`, `STATE.md`);
- requisitos con ID y escenarios Given/When/Then en specs vivas;
- propuestas con clasificación A–E y nivel;
- `design.md`, deltas y `evidence.md` en Nivel 2+;
- secciones de evidencia y matriz de aceptación;
- sincronización declarada en specs vivas y `STATE.md`;
- tareas con `Cubre:` y `Verificación:`;
- preguntas abiertas en propuestas `APPROVED`;
- cambios `MERGED` que siguen en `changes/` (aviso).

Opciones:

- `--spec-dir`: directorio `/spec` a validar (por defecto `spec`).
- `--root`: raíz del proyecto para comprobar `AGENTS.md` (por defecto `.`).
- `--strict`: trata los avisos como errores.

Códigos de salida: `0` correcto; `1` errores (o avisos en modo `--strict`).

## CI

`.github/workflows/rsdd.yml` ejecuta el validador sobre `spec` y sobre
`examples/minimal/spec` en cada push a `main` y en cada PR.
