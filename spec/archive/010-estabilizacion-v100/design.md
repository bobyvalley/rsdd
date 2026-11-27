# DESIGN — [010-estabilizacion-v100] Estabilización Core v1.0.0 y Runtime Conformance

## 1. Enfoque técnico elegido

1. **Resolución resiliente de raíz (`_resolve_repo_root`)**: comprueba
   `CLI_DIR.parents[2] / "templates"`, luego `Path(sys.prefix) / "share" / "rsdd"`
   (instalación vía `pip`/`pipx`) y fallback `CLI_DIR.parents[2]`.
2. **Hash real del diff (`_compute_diff_hash`)**: calcula `sha256` sobre
   `git -C <repo_root> diff <base>..<head>` (timeout 5s) con fallback al comando
   literal fuera de Git.
3. **Aviso no rompiente de placeholders en `log.md`**: `WARN` en `rsdd_check.py`
   y `close_check` cuando aparecen `[Tarea TXX]`, `[Fecha]` o `[Enlace a`.
4. **Registro en `STATE.md` (`_append_archive_event_to_state`)**: inserta la
   entrada de archivo en `## 2. Última acción relevante` sin duplicados.
5. **Suite `contracts/conformance/`**: 5 tests `unittest` en biblioteca estándar
   integrados en `.github/workflows/rsdd.yml`.

## 2. Alternativas descartadas

- Exigir `git` o dependencias de terceros en runtime: rompe `ADR-0004`.

## 3. Puertos, adaptadores y contratos

- `contracts/runtime-conformance.md` pasa a `1.0.0`.
- `contracts/change-manifest.v1.md` añade `"diff_hash"` en Esquema C.

## 4. Modelo de datos, migraciones e idempotencia

- 100% compatible con repositorios `0.6.x`; documentado en `docs/15-migracion-v1.md`.

## 5. Seguridad, privacidad y observabilidad

- `sha256` del diff aporta trazabilidad criptográfica reproducible en `evidence.md`.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
