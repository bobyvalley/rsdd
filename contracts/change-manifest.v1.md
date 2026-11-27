# Contrato de Manifiesto Ejecutable (`change-manifest.v1`)

Versión: `1.2.0` | Compatible con: `R-SDD Core >= 0.5.0`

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
  "status": "APPROVED",
  "level": 2,
  "override": false,
  "objective": "Resumen del apartado '1. Por qué' de proposal.md",
  "scope": {
    "allowed_paths": ["src/auth/**", "tests/auth/**"],
    "read_only_contracts": ["contracts/account-lockout.v1.md"]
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
      "status": "PENDING"
    }
  ],
  "git_base": "e492bf5"
}
```

> Retrocompatibilidad: `Rutas permitidas` y `Contratos de solo lectura` admiten
> tanto lista en una línea como sub-viñetas multilínea (`  - \`ruta\``). Si
> `proposal.md` omite `Rutas permitidas`, `Contratos de solo lectura`,
> `## 5. Criterios de aceptación` o `## 6. Fuera de alcance`, los campos
> correspondientes (`allowed_paths`, `read_only_contracts`, `acceptance_criteria`,
> `out_of_scope`) se exportan como `[]`.

---

## Esquema B — Resultados de ejecución (`rsdd evidence build <id> --results <json>`)

Entrada estructurada que un runtime entrega para generar
`spec/changes/<id>/evidence.md` y comprobar reescalado obligatorio:

```json
{
  "base": "e492bf5",
  "head": "abc1234",
  "gates": [
    { "name": "Tests", "command": "python -m unittest", "result": "OK — 12 tests" }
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
  }
}
```

Si `observed_risk` produce un nivel mayor que el declarado en `proposal.md`,
`evidence build` genera `evidence.md` marcando reescalado obligatorio y devuelve
código de salida `2`.
