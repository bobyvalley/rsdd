# DESIGN — [005-studio-ingles-y-multirepo] Studio local opcional, traducción al inglés y guía multi-repo

## 1. Enfoque técnico elegido

1. **`packs/studio/` *local-first***: servidor HTTP estándar (`ThreadingHTTPServer`
   en `127.0.0.1`) que lee y escribe directamente los `.md` de `/spec` sin base
   de datos intermedia, delegando validación, clasificación, creación de cambios
   y `close-check` en `scripts/rsdd_check.py` y `packs/toolkit/cli/rsdd.py`.
2. **Seguridad**: `safe_resolve` verifica contención estricta dentro de
   `spec_dir.resolve()`, `PUT /api/file` exige extensión `.md` y bloquea con `403`
   cualquier escritura en `spec/archive/`. El frontend escapa todo texto dinámico
   antes de renderizarlo en el DOM.
3. **Traducción consolidada (`docs/en/`)**: `README.en.md` + 4 guías temáticas
   que cubren todo el método sin duplicar 14 archivos traducidos difíciles de
   sincronizar.
4. **Multi-repositorio**: guía práctica + contrato de evento de ejemplo
   `contracts/examples/account-lockout.v1.md`.

## 2. Alternativas descartadas

- **Frontend con React/Vite/Node**: introduciría `package.json` y dependencias
  externas. Descartada (`ADR-0004`, `ADR-0008`).
- **Base de datos SQLite en Studio**: crearía doble fuente de verdad frente a
  `/spec`. Descartada.

## 3. Puertos, adaptadores y contratos

- Endpoints REST locales de Studio: `/`, `/static/*`, `/api/status`,
  `/api/files`, `/api/file`, `/api/classify`, `/api/changes`, `/api/close-check`.
- CI aislado en `.github/workflows/studio.yml` disparado por cambios en
  `packs/studio/**`, `packs/toolkit/cli/**` o `scripts/rsdd_check.py`.

## 4. Modelo de datos, migraciones e idempotencia

- 100% compatible con `v0.4.0`. Retirar `packs/studio/` deja `/spec` intacto.

## 5. Seguridad, privacidad y observabilidad

- Bind exclusivo en `127.0.0.1` por defecto; anti path traversal (`403`);
  `archive/` solo lectura (`403`).

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: desfase futuro entre `docs/` y `docs/en/`. Mitigación: consolidar en
  4 guías temáticas y enlazar al español como fuente canónica (`ADR-0002`).
- Plan de rollback: eliminar `packs/studio/`, `docs/en/`, `README.en.md` y
  `.github/workflows/studio.yml`.
- ADRs asociadas: `/spec/decisions/0008-studio-local-sin-dependencias-y-traduccion-ingles.md`.
