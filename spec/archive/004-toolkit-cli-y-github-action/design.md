# DESIGN — [004-toolkit-cli-y-github-action] Toolkit ejecutable (CLI ligera y GitHub Action)

## 1. Enfoque técnico elegido

Construir `packs/toolkit/cli/rsdd.py` como módulo y CLI en Python 3 estándar
(`argparse`, `pathlib`, `re`, `shutil`, `subprocess`, `datetime`) con funciones
puras testeables y `main(argv)`.

- `rsdd check` delega en `scripts/rsdd_check.py` importando sus utilidades y
  validadores sin duplicar reglas.
- `packs/toolkit/action/action.yml` es una Composite Action que configura Python
  y ejecuta `scripts/rsdd_check.py` con las opciones configuradas.

## 2. Alternativas descartadas

- **Crear un `pyproject.toml` en la raíz**: contaminaría la raíz `Core`.
  Descartada; vive autocontenido en `packs/toolkit/cli/`.
- **Duplicar la lógica de `rsdd_check.py` dentro de `rsdd.py`**: rompería la
  fuente única de verdad. Descartada; se importa y delega directamente.
- **GitHub Action en Node.js o Docker**: añadiría dependencias y mantenimiento
  innecesarios frente a una Composite Action sobre Python estándar. Descartada.

## 3. Puertos, adaptadores y contratos

- Subcomandos expuestos por `packs/toolkit/cli/rsdd.py`:
  `init`, `check`, `classify`, `change new`, `change close-check`, `status`.
- Inputs de `packs/toolkit/action/action.yml`:
  `spec-dir`, `root`, `strict`, `check-links`, `python-version`.
- Degradación limpia: retirar `packs/toolkit/` no afecta a `Core` ni a
  `scripts/rsdd_check.py`.

## 4. Modelo de datos, migraciones e idempotencia

- Compatible 100% con proyectos `v0.2.x` y `v0.3.0`.
- `rsdd init` omite archivos existentes salvo `--force`.

## 5. Seguridad, privacidad y observabilidad

- Sin llamadas de red, sin secretos, sin dependencias externas.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: divergencia entre `scripts/init-rsdd.*` y `rsdd init`. Mitigación:
  replicar exactamente la misma estructura de perfiles (`minimal`, `standard`,
  `full`) y validarla en `unittest`.
- Plan de rollback: eliminar `packs/toolkit/cli/`, `packs/toolkit/action/` y
  revertir la referencia en `.github/workflows/rsdd.yml`.
