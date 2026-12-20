<!-- R-SDD · Delta de spec · Cambio 024-archive-y-review-ergonomia sobre dominio: verificacion -->

# DELTA DE SPEC — Cambio 024-archive-y-review-ergonomia sobre dominio: verificacion

Spec viva base: `/spec/specs/verificacion/spec.md`

## ADDED (requisitos y RNF nuevos)

### [VER-R14] Fusión limpia de dominios nuevos y ergonomía de revisión sobre working tree

Descripción: `rsdd change archive` inicializa specs vivas nuevas sin los bloques placeholder `[DOM-R01]`/`[DOM-R02]` ni la fila `[NNN-slug]` de la plantilla (evitando la pérdida silenciosa de requisitos `ADDED` con prefijo `DOM` y garantizando `0` hallazgos `SPEC-TRIVIAL-SCENARIO` en `rsdd lint --strict`); `rsdd review check-scope` expande directorios untracked con `git status --porcelain -uall` y admite `STATE.md` sincronizado por `rsdd state sync` (bloqueable con `--strict-state`); `rsdd change export` y `rsdd review pack` respetan el nivel escalado declarado en `proposal.md` (`max(classified, declared)`) y calculan una huella `sha256` real del working tree (cambios rastreados y archivos untracked) cuando no se indica `--base`.

- Escenario: Archivo de dominio nuevo con requisitos `DOM-R01` y `DOM-R02` pasa `rsdd lint --strict`
  - Given un cambio activo listo para cierre sobre un dominio nuevo sin spec viva previa cuyos deltas `ADDED` definen `[DOM-R01]` y `[DOM-R02]`
  - When se ejecuta `rsdd change archive <id>` y a continuación `rsdd lint --strict`
  - Then la spec viva creada contiene los requisitos reales `[DOM-R01]` y `[DOM-R02]` sin placeholders de plantilla ni fila `[NNN-slug]` y `rsdd lint --strict` reporta `0` hallazgos `SPEC-TRIVIAL-SCENARIO`

- Escenario: `check-scope` expande directorios untracked y tolera `STATE.md` sincronizado
  - Given un repo Git con archivos nuevos dentro de un directorio untracked permitido en `scope.allowed_paths` y con `spec/STATE.md` actualizado por `rsdd state sync`
  - When se ejecuta `rsdd review check-scope <id>` sin `--files`
  - Then devuelve `compliant = True`; y si `STATE.md` está desfasado o se invoca con `--strict-state`, reporta violación `OUT-OF-SCOPE`

- Escenario: Nivel escalado y `diff_hash` real de working tree en `export` y `review pack`
  - Given un cambio Nivel 2 escalado deliberadamente desde suma A–E igual a `3` con cambios sin commitear (rastreados y untracked)
  - When se ejecutan `rsdd change export <id>` y `rsdd review pack <id>` sin `--base`
  - Then reportan `level = 2` y `review pack` emite un `diff_hash` `sha256` distinto del hash vacío que refleja el contenido real del working tree
