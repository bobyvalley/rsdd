# Ejemplo mínimo — Turnos

Este ejemplo muestra R-SDD aplicado de punta a punta en un proyecto pequeño de
gestión de turnos. No es código ejecutable: es el **expediente documental** que
R-SDD produciría.

## Qué demuestra

- Una spec viva real de un dominio (`auth`) con requisitos y escenarios.
- Un cambio Nivel 2 con **override por seguridad** (E=2) aunque la suma sea 4.
- Propuesta, diseño, tareas, log, evidencia, delta y ADR.
- Cierre completo: deltas fusionados, cambio archivado y `STATE.md` actualizado.
- Un `AGENTS.md` listo para que un agente retome el trabajo.

## Mapa

```text
examples/minimal/
├── AGENTS.md
└── spec/
    ├── CONSTITUTION.md
    ├── PROJECT.md
    ├── STATE.md
    ├── GLOSSARY.md
    ├── decisions/
    │   └── 0001-contador-de-intentos-en-base-de-datos.md
    ├── specs/auth/spec.md
    ├── changes/README.md          (sin cambios activos)
    └── archive/001-bloqueo-de-cuenta/
        ├── proposal.md
        ├── design.md
        ├── tasks.md
        ├── log.md
        ├── evidence.md
        └── specs/auth/spec.md     (delta ADDED AUTH-R03)
```

## Cómo leerlo

1. Empieza por `spec/STATE.md`: es lo primero que leería un agente.
2. Lee `spec/specs/auth/spec.md`: la verdad actual del dominio.
3. Abre `spec/archive/001-bloqueo-de-cuenta/proposal.md`: por qué se hizo y cómo
   se clasificó.
4. Sigue con `design.md`, `tasks.md`, el delta y `log.md`.
5. Comprueba que el requisito `AUTH-R03` del delta aparece ya fusionado en la
   spec viva.

## Validación

```bash
python scripts/rsdd_check.py --spec-dir examples/minimal/spec
```
