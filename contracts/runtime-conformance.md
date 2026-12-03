# Contrato de conformidad de Runtime (`Runtime-Compliant`)

Versión del contrato: `1.0.0` | Compatible con: `R-SDD Core >= 1.0.0`

## 1. Propósito

Este contrato define qué debe leer, respetar y emitir cualquier motor de
ejecución externo (humano asistido o runtime automatizado de agentes) para
declararse **R-SDD Runtime-Compliant** sin acoplar `Core` a ninguna herramienta.

## 2. Entradas que el runtime debe leer

Antes de proponer o modificar código, el runtime lee únicamente el contexto
mínimo (`AGT-R01`):

- `spec/CONSTITUTION.md` (reglas obligatorias y comandos de Capa 1).
- `spec/STATE.md` (estado global y cambios activos).
- `spec/specs/<dominio>/spec.md` únicamente de los dominios afectados.
- Contratos aplicables en `contracts/`.
- Artefactos del cambio en `spec/changes/<id>/`: `proposal.md`, `design.md`
  (Nivel 2+) y `tasks.md`.

## 3. Invariantes obligatorios de ejecución

Un runtime conforme debe garantizar en ejecución:

1. **Bloqueo en preguntas abiertas (Paso 3)**: no diseña ni codifica mientras
   `proposal.md` tenga preguntas abiertas sin resolver (`NEEDS_CONTEXT`).
2. **Puerta humana en Nivel 2+ (Paso 6)**: no escribe código de producción sin
   aprobación humana explícita registrada en `proposal.md`.
3. **Fronteras de autonomía (`AGT-R03`)**: nunca modifica `/spec/specs/` ni
   tests de aceptación para forzar un resultado en verde; nunca introduce
   secretos, credenciales ni datos personales reales.
4. **Separación de roles (`AGT-R04`)**: en Nivel 2+, la revisión independiente
   (Capa 3) la realiza un revisor sin contexto de implementación sobre un
   candidato congelado (commit o diff reproducible).
5. **Reescalado en caliente (`MET-R04`, `MET-R08`)**: si durante la ejecución
   aparece `B=2`, `E=2` o un riesgo superior al declarado, detiene el cierre,
   actualiza la clasificación y solicita aprobación humana. El nivel nunca baja.
6. **Precondición de commit base con el cambio aprobado**: antes de lanzar
   un agente implementador en un worktree o rama aislada, el commit base debe
   contener ya los artefactos aprobados de `spec/changes/<id>/` (`proposal.md`,
   `design.md`, deltas y `tasks.md`). Así el diff refleja solo cambios de
   implementación y el control de `scope.allowed_paths` (`AGT-R04`) no produce
   falsos positivos ni permite alterar la spec.

## 4. Salidas verificables obligatorias

Al ejecutar o cerrar un cambio, el runtime debe dejar en el repositorio:

- `spec/changes/<id>/tasks.md`: tareas actualizadas con estado (`DONE`,
  `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`).
- `spec/changes/<id>/log.md`: decisiones menores, supuestos, desviaciones y
  estado final (`MERGED` o `ABANDONED`).
- `spec/changes/<id>/evidence.md` (obligatorio en Nivel 2+): las 8 secciones
  canónicas completas (identidad, candidato congelado, puertas reales, matriz de
  aceptación, revisión independiente con hallazgos trazables, decisiones/supuestos,
  riesgo observado y unificación).
- **Paso 9 (Unificar)**: deltas fusionados en `spec/specs/<dominio>/spec.md`,
  fechas `Última sincronización` actualizadas en specs vivas y `STATE.md`, y
  carpeta archivada en `spec/archive/<id>/`.

## 5. Verificación de conformidad

La conformidad estructural y de cierre se verifica ejecutando:

```bash
python scripts/rsdd_check.py --spec-dir spec --strict
python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change <NNN-slug>
```

El código de salida de ambos comandos debe ser `0`.

La suite ejecutable oficial de certificación (`Runtime-Compliant`) está
disponible en [`conformance/README.md`](conformance/README.md).

Para consumir los requisitos y tareas en formato JSON determinista y generar
`evidence.md` desde resultados reales, consulta
[`change-manifest.v1.md`](change-manifest.v1.md).

## 6. Fuera del contrato

R-SDD no especifica ni restringe la arquitectura interna del runtime: colas,
workers, leases, sandboxes, modelos de LLM, SDKs ni interfaz gráfica quedan
totalmente bajo responsabilidad del runtime externo.

> Nota informativa: si `proposal.md` declara opcionalmente `Red (opcional)` o
> `Comandos permitidos (opcional)`, `rsdd change export` los expone en
> `permissions` (`network`, `allowed_commands`) para que el runtime externo
> pueda aplicarlos como política de mínimo privilegio en su sandbox.
