# Contrato de Manifiesto Ejecutable (`change-manifest.v1`)

Versión: `1.4.0` | Compatible con: `R-SDD Core >= 0.5.0` (estable para `R-SDD 1.0.0`)

Este contrato define los dos esquemas JSON deterministas utilizados para integrar
un runtime externo (`Runtime-Compliant`) con `R-SDD` manteniendo Markdown puro
como fuente única de verdad (`ADR-0009`).

---

## Esquema A — Manifiesto de salida (`rsdd change export <id>`)

Compilación de solo lectura generada desde `spec/CONSTITUTION.md`,
`spec/changes/<id>/proposal.md`, `specs/*/spec.md` y `tasks.md` (ordenadas
topológicamente por `Dependencias:`):

```json
{
  "schema_version": "1.2",
  "change_id": "001-ejemplo",
  "parent": null,
  "status": "APPROVED",
  "level": 2,
  "override": false,
  "objective": "Resumen del apartado '1. Por qué' de proposal.md",
  "scope": {
    "allowed_paths": ["src/auth/**", "tests/auth/**"],
    "read_only_contracts": ["contracts/account-lockout.v1.md"]
  },
  "permissions": {
    "network": "none",
    "allowed_commands": ["python", "git"]
  },
  "acceptance_criteria": [
    "[AUTH-R04] Escenario: bloqueo\n- Given 4 intentos fallidos\n- When falla el 5º intento\n- Then cuenta bloqueada 15 minutos",
    "RNF: latencia p99 < 150 ms."
  ],
  "out_of_scope": [
    "Cambios en el proveedor de identidad externo."
  ],
  "axes": { "a": 1, "b": 1, "c": 0, "d": 1, "e": 2 },
  "open_questions": [],
  "constitution_gates": ["python -m unittest", "python scripts/rsdd_check.py --spec-dir spec --strict"],
  "domains": {
    "auth": {
      "added": [
        {
          "id": "AUTH-R04",
          "title": "Bloqueo temporal",
          "description": "...",
          "scenarios": [
            { "name": "bloqueo", "given": "...", "when": "...", "then": "...", "and": [] }
          ]
        }
      ],
      "modified": [],
      "removed": []
    }
  },
  "tasks": [
    {
      "id": "T01",
      "done": false,
      "description": "Implementar bloqueo",
      "covers": ["AUTH-R04"],
      "verification": "unittest",
      "dependencies": [],
      "assignee": "agente-backend",
      "model_tier": "executor",
      "status": "PENDING"
    }
  ],
  "git_base": "e492bf5"
}
```

> Retrocompatibilidad: `Rutas permitidas`, `Contratos de solo lectura` y
> `Comandos permitidos` admiten tres formatos: (1) lista en una línea,
> (2) sub-viñetas multilínea (`  - \`ruta\``) y (3) líneas de continuación
> sangradas (con espacios o tabuladores normalizados a 4 espacios) compuestas
> exclusivamente por valores entre comillas invertidas y separadores `,`, `.`,
> `y` o `and` (deduplicando resultados en orden). Las continuaciones **sin
> comillas invertidas** no se leen de forma intencionada para evitar absorber
> notas en prosa como rutas o comandos. Si `proposal.md` omite `Rutas
> permitidas`, `Contratos de solo lectura`, `## 5. Criterios de aceptación` o
> `## 6. Fuera de alcance`, los campos correspondientes (`allowed_paths`,
> `read_only_contracts`, `acceptance_criteria`, `out_of_scope`) se exportan
> como `[]`. `constitution_gates` filtra además placeholders de plantilla
> (`[...]`, `<...>`). Si se omiten `Red (opcional)` o `Comandos permitidos
> (opcional)`, `"permissions"` se exporta como
> `{"network": null, "allowed_commands": []}` sin alterar `scope`.
> Cada tarea en `"tasks"` puede declarar opcionalmente `Perfil modelo:`
> (`architect` | `executor`) en `tasks.md`; si se omite o conserva placeholder,
> se exporta como `"model_tier": null`.

---

## Esquema B — Contrato de entrada de evidencia (`evidence-input.v1`, `rsdd evidence build <id> --results <json>`)

Entrada estructurada y versionada que cualquier orquestador o script externo
entrega para generar `spec/changes/<id>/evidence.md` y comprobar reescalado
obligatorio (`"schema_version"` es opcional por retrocompatibilidad y asume
`"1.0"` si se omite; admite `"1.0"` o `"evidence-input.v1"`):

```json
{
  "schema_version": "1.0",
  "base": "e492bf5",
  "head": "abc1234",
  "implementer": "agente-implementador",
  "gates": [
    { "name": "Tests", "command": "python -m unittest", "result": "OK — 12 tests", "exit_code": 0 }
  ],
  "matrix": [
    { "criterion": "AUTH-R04", "verification": "unittest", "evidence": "test_lockout OK" }
  ],
  "review": {
    "reviewer": "revisor-independiente",
    "scope": "spec, deltas, constitución, criterios y riesgos",
    "findings": [
      { "id": "H01", "severity": "LOW", "criterion": "AUTH-R04", "detail": "Mensaje claro", "disposition": "fixed" }
    ],
    "result": "aprobado"
  },
  "decisions": [
    { "id": "D01", "detail": "Contador en memoria", "risk": "bajo", "evidence": "design.md", "disposition": "aceptada" }
  ],
  "observed_risk": {
    "a": 1, "b": 1, "c": 0, "d": 1, "e": 2,
    "justifications": {
      "a": "Un dominio",
      "b": "Reversible con esfuerzo",
      "c": "Sin dudas",
      "d": "Un equipo",
      "e": "Seguridad"
    }
  },
  "tasks": [
    { "id": "T01", "status": "DONE" }
  ],
  "execution_trace": [
    { "task_id": "T01", "command": "python -m unittest", "exit_code": 0, "summary": "12 tests OK" }
  ]
}
```

El campo `"tasks"` es opcional: si se proporciona, `evidence build` actualiza
los checkboxes (`[x]` para `DONE`/`DONE_WITH_CONCERNS`) y el campo `Estado:` en
`spec/changes/<id>/tasks.md`. Los campos `"implementer"` (por defecto
`"runtime / agente ejecutor"`) y `"exit_code"` (en cada objeto de `gates[]`)
son también opcionales: si `"implementer"` coincide con `review.reviewer`
(`INV-05`) o una puerta carece de comando ejecutable, `evidence build` falla
con código `1`. Si `observed_risk` produce un nivel mayor que el declarado en
`proposal.md`, `evidence build` genera `evidence.md` marcando reescalado
obligatorio y devuelve código de salida `2`. El campo `"execution_trace"` es
igualmente opcional: cada elemento debe incluir `task_id` y `command` (texto no
vacío), `exit_code` (entero, no booleano) y opcionalmente `summary`; cuando tiene
elementos, genera la sección `## 9. Traza de ejecución` al final de
`evidence.md` sin interferir con `## 3. Puertas deterministas`.

---

## Esquema C — Salida estructurada de evidencia (`rsdd evidence build <id> --results <json> [--json] [--json-out <ruta>]`)

Compilación JSON de solo lectura opcional para runtimes externos y CI
(`evidence.md` sigue siendo la fuente única de verdad en `/spec` según
`ADR-0009`):

```json
{
  "schema_version": "1.3",
  "change_id": "001-ejemplo",
  "implementer": "agente-implementador",
  "evidence_path": "spec/changes/001-ejemplo/evidence.md",
  "date": "2026-11-27",
  "base": "e492bf5",
  "head": "abc1234",
  "diff_hash": "sha256:... (`git diff e492bf5..abc1234`)",
  "declared_level": 2,
  "observed_level": 2,
  "final_level": 2,
  "override": false,
  "rescaled": false,
  "gates": [],
  "matrix": [],
  "review": {},
  "tasks_updated": ["T01"],
  "execution_trace": []
}
```
