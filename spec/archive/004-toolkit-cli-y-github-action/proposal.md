# PROPOSAL — [004-toolkit-cli-y-github-action] Toolkit ejecutable (CLI ligera y GitHub Action)

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

En `v0.3.0`, `packs/toolkit/` ofrece flujos conversacionales para agentes, pero
crear cambios Nivel 2 manualmente, calcular A–E sin olvidos, verificar el
cierre antes de archivar o integrar `rsdd_check.py` en repositorios externos
todavía requiere copiar archivos y ejecutar comandos a mano.

Dotar a `Toolkit` de una CLI ligera sin dependencias (`rsdd.py`) y una GitHub
Composite Action reutilizable permite validar `v0.3.0` + `v0.4.0` en proyectos
reales (Fase 2) manteniendo la degradación limpia.

## 2. Qué cambia

- CLI opcional en Python estándar `packs/toolkit/cli/rsdd.py` con subcomandos:
  `init`, `check`, `classify`, `change new`, `change close-check` y `status`.
- Suite de tests unitarios `packs/toolkit/cli/test_rsdd_cli.py`.
- GitHub Composite Action reutilizable `packs/toolkit/action/action.yml` y su
  documentación `packs/toolkit/action/README.md`.
- Ampliación de `VER-R10` en `spec/specs/verificacion/spec.md`.
- Dogfooding en `.github/workflows/rsdd.yml` y actualización de docs/`README.md`.
- Publicación de `v0.4.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `packs/toolkit/`, CI, `spec/specs/verificacion/`, `docs/` y `README.md` |
| B. Reversibilidad | 1 | Reversible con esfuerzo; `packs/toolkit/` es opcional con degradación limpia |
| C. Incertidumbre | 0 | Subcomandos, entradas/salidas y tests definidos en el plan |
| D. Personas | 1 | Usuarios del método y equipos que integren R-SDD en CI |
| E. Exposición | 1 | Repositorio público, sin credenciales ni datos personales |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: ninguno rompedor; añade CLI opcional y Action.
- Riesgo global: Medio.
- Reversibilidad: Parcial (reversible retirando `packs/toolkit/cli` y `action/`).

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [CLI-R01] Cálculo determinista de riesgo (`rsdd classify`).
  - Given los ejes `A=1, B=2, C=0, D=0, E=0`
  - When se ejecuta `rsdd classify`
  - Then calcula `total=3`, aplica override `B=2` y devuelve `Nivel 2`
- [CLI-R02] Inicialización con perfil y pack (`rsdd init`).
  - Given un directorio vacío
  - When se ejecuta `rsdd init --profile full --pack delivery`
  - Then crea la estructura base + `brief.md`, `prd.md` y `vision.md`, y pasa `rsdd check`
- [CLI-R03] Creación de cambio autonumerado (`rsdd change new`).
  - Given un proyecto con cambios previos
  - When se ejecuta `rsdd change new demo --level 2 --domains auth,pagos`
  - Then crea `NNN-demo` con `proposal.md`, `design.md`, `tasks.md`, `log.md`, `evidence.md` y deltas
- [VER-R10] Comprobación previa al cierre (`rsdd change close-check`) y Action CI.
  - Given un cambio Nivel 2 con tareas pendientes o `evidence.md` incompleto
  - When se ejecuta `rsdd change close-check`
  - Then devuelve código `1` bloqueando el cierre; cuando está completo devuelve `0`
- RNF: cero dependencias externas (`ADR-0004`); `rsdd check` delega en
  `scripts/rsdd_check.py` sin duplicar lógica.

## 6. Fuera de alcance de este cambio

- UI local `packs/studio/` (`v0.5.0`).
- Traducción al inglés (`P02`, `v0.5.0`).
- Empaquetado en PyPI / `pyproject.toml` en la raíz del repositorio.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Ubicación de la CLI sin contaminar la raíz?
  - Respuesta humana: `packs/toolkit/cli/rsdd.py` en Python estándar (`ADR-0004`).
- [x] [Q02] ¿Tipo de GitHub Action?
  - Respuesta humana: Composite Action en `packs/toolkit/action/action.yml` sin Node/Docker.
- [x] [Q03] ¿Estado de Fase 2 en `spec/ROADMAP.md`?
  - Respuesta humana: se mantiene `PENDING` hasta validar en proyectos reales.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
