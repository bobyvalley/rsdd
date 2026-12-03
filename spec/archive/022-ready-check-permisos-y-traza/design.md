<!-- R-SDD · Plantilla: design.md · Nivel: 2+ · Obligatoria antes de implementar -->

# DESIGN — 022-ready-check-permisos-y-traza

## 1. Arquitectura y decisiones técnicas

1. **Puerta `ready_check` en `rsdd_engine.py` + `rsdd change ready-check`**:
   - Simétrica a `close_check`, valida completitud de `proposal.md` (`APPROVED` en Nivel 2+, 0 preguntas abiertas, `## 1. Por qué`, `## 5. Criterios de aceptación` con `Given/When/Then` sin placeholders, `## 6. Fuera de alcance`), `Padre:`, deltas sin colisiones `ADDED`, cobertura 100 % de requisitos delta en `tasks.md` (al menos 1 tarea y grafo acíclico) y 0 hallazgos `HIGH` de calidad/secretos dentro de `change_dir`.
   - Expone salida legible y `--json` (`{"ready": bool, "change_id": str, "errors": [...], "warnings": [...]}`).

2. **`permissions` como clave top-level en `change-manifest.v1` (Esquema A)**:
   - Se mantiene `scope` intacto (`allowed_paths`, `read_only_contracts`) y `schema_version: "1.2"` para no romper ningún consumidor ni test existente.
   - Se añade `"permissions": {"network": "none" | "local" | "restricted" | null, "allowed_commands": [...]}` extraído de `Red (opcional)` y `Comandos permitidos (opcional)` en `proposal.md`.

3. **`execution_trace` opcional en `evidence-input.v1` (Esquema B) y `## 9. Traza de ejecución`**:
   - Se valida en `validate_evidence_input` cada elemento (`task_id` str no vacío, `command` str no vacío, `exit_code` int excluyendo `bool`, `summary` str opcional).
   - Se añade `## 9. Traza de ejecución` al final de `evidence.md` **solo** cuando `execution_trace` contiene elementos, evitando interferir con `## 3. Puertas deterministas` en `scripts/rsdd_check.py` (permitiendo registrar intentos fallidos previos con `exit_code != 0` durante *self-healing* sin falsos positivos).
   - Se propaga `"execution_trace"` al `Esquema C`.

## 2. Riesgos y mitigaciones

- **Riesgo**: falsos positivos si una plantilla o propuesta antigua no tiene `Red`/`Comandos permitidos` o `execution_trace`.
  - **Mitigación**: todos los campos nuevos son opcionales; por defecto exportan `network: null`, `allowed_commands: []` y `execution_trace: []` sin emitir `## 9`.
