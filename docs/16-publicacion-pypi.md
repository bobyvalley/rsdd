# 16. Publicación en PyPI e instalación (`rsdd-cli`)

`rsdd-cli` empaqueta la CLI ligera y el motor determinista de R-SDD en
Python 3 estándar (`dependencies = []`, conforme a `ADR-0004`).

---

## 1. Instalación para usuarios

Una vez publicado en PyPI:

```bash
pipx install rsdd-cli
# o con pip:
pip install rsdd-cli
rsdd --version
```

Instalación directa desde un tag reproducible de GitHub (útil antes de
publicar en PyPI o para pinear versión exacta en `pyproject.toml`, compatible
con Python 3.10–3.14):

```bash
pip install "rsdd-cli @ git+https://github.com/bobyvalley/rsdd.git@v1.15.0"
python -m rsdd --version
```

Instalación directa desde el repositorio local o clonado:

```bash
pip install .
# o con pipx:
pipx install .
```

---

## 2. Publicación automatizada (OIDC Trusted Publishing)

El workflow [`.github/workflows/publish-pypi.yml`](../.github/workflows/publish-pypi.yml)
publica en PyPI **sin tokens estáticos**, usando Trusted Publishing (OIDC):

1. En PyPI → **Your projects / Publishing**, añade un *Pending Publisher*:
   - **PyPI Project Name**: `rsdd-cli`
   - **Owner**: `bobyvalley`
   - **Repository name**: `rsdd`
   - **Workflow name**: `publish-pypi.yml`
   - **Environment name**: `pypi`
2. En GitHub → **Settings → Environments**, crea el entorno `pypi` (opcionalmente
   con aprobación manual de despliegue).

---

## 3. Checklist de release

1. Verifica que `VERSION` y `version` en `pyproject.toml` coinciden.
2. Ejecuta `rsdd_check.py --strict --check-links`, `rsdd lint` y las 5 suites `unittest`.
3. Crea el tag `vX.Y.Z` y publica la **GitHub Release**: el workflow construirá
   el wheel, ejecutará el smoke test de instalación y publicará en PyPI.
