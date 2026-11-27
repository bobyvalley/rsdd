# 15. Guía de migración a R-SDD `v1.0.0`

Conforme a [`ADR-0003`](../spec/decisions/0003-versionado-semver-y-spec-normativa.md),
esta guía documenta la actualización desde versiones `0.x` a **`1.0.0`**.

---

## 1. Compatibilidad general

**R-SDD `v1.0.0` es 100% retrocompatible con los artefactos de `0.6.x`.** No hay
cambios rompientes en el formato Markdown de `/spec` ni en el esquema de salida
de `change export` (`schema_version: "1.2"`).

---

## 2. Desde `v0.6.x` a `v1.0.0`

1. **Si usas scripts o copia vendored**: sustituye `scripts/` y
   `packs/toolkit/cli/` por la versión `1.0.0`.
2. **Si prefieres instalar la CLI sin dependencias externas** (`ADR-0004`):

   ```bash
   pip install .
   # o en entorno aislado:
   pipx install .
   rsdd --version
   ```

3. **Sin cambios obligatorios en `/spec`**: tus specs vivas, `STATE.md`,
   `proposal.md`, `tasks.md` y `evidence.md` siguen siendo válidos.
4. **Nuevas capacidades disponibles automáticamente**:
   - `rsdd --version`
   - Hash `sha256` real del diff en `evidence build`
   - Aviso (`WARN`) si un `log.md` `MERGED` conserva placeholders (`[Tarea TXX]`,
     `[Fecha]`, `[Enlace a`)
   - Registro automático del evento en `## 2. Última acción relevante` de
     `STATE.md` al ejecutar `change archive`
   - Suite oficial de certificación en [`contracts/conformance/`](../contracts/conformance/README.md)

---

## 3. Desde `v0.1.x` – `v0.5.x` a `v1.0.0`

1. Asegúrate de que cada spec viva tiene cabecera
   `Última sincronización: YYYY-MM-DD (...)`.
2. Añade `evidence.md` con las 8 secciones canónicas en los cambios Nivel 2+
   activos o cerrados que vayas a auditar.
3. Añade `Cubre:` y `Verificación:` en todas las tareas de `tasks.md` activos.
4. Ejecuta el validador estricto para comprobar coherencia completa:

   ```bash
   python scripts/rsdd_check.py --spec-dir spec --strict --check-links
   ```

---

## 4. Qué queda congelado en `1.0.0`

- Especificación normativa `R-SDD Core` en `/spec/specs/*/spec.md`.
- Contrato [`contracts/runtime-conformance.md`](../contracts/runtime-conformance.md) (`1.0.0`).
- Contrato [`contracts/change-manifest.v1.md`](../contracts/change-manifest.v1.md) (`1.3.0`, retrocompatible con `1.0`–`1.2`).
- Guía multi-repo [`contracts/multi-repo-guide.md`](../contracts/multi-repo-guide.md) (`1.0.0`).
