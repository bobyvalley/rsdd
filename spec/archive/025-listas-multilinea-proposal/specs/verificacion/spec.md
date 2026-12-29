<!-- R-SDD · Delta de spec · Cambio 025-listas-multilinea-proposal sobre dominio: verificacion -->

# DELTA DE SPEC — Cambio 025-listas-multilinea-proposal sobre dominio: verificacion

Spec viva base: `/spec/specs/verificacion/spec.md`

## ADDED (requisitos y RNF nuevos)

### [VER-R15] Lectura multilínea de listas de rutas y comandos en `proposal.md`

Descripción: `_extract_path_list()` en `rsdd_engine.py` lee listas de
`Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos` tanto en
una línea y en sub-viñetas (`  - \`...\``) como en líneas de continuación
sangradas (con espacios o tabuladores normalizados a 4 espacios) que contengan
exclusivamente valores entre comillas invertidas y separadores `,`, `.`, `y` o
`and`, deduplicando resultados en orden. Las continuaciones sin comillas
invertidas, la prosa intermedia, las líneas vacías, la sangría insuficiente o
igual a la sub-viñeta y las cabeceras `Ninguna restricción` no se incorporan
como rutas ni comandos, preservando el esquema `change-manifest.v1` `1.2` y la
protección `CONTRACT-READONLY` en `rsdd review check-scope`.

- Escenario: Continuaciones sangradas en `Rutas permitidas`, `Contratos de solo lectura` y `Comandos permitidos`
  - Given un `proposal.md` con valores entre comillas invertidas repartidos en 2 o más líneas sangradas con espacios o tabuladores, incluyendo conectores `,`, `.`, `y`, `and`, etiqueta vacía o sub-viñetas con continuación
  - When se ejecuta `rsdd change export <id>`
  - Then `scope.allowed_paths`, `scope.read_only_contracts` y `permissions.allowed_commands` incluyen 100 % de los valores en orden y sin duplicados

- Escenario: Guardas negativas ante prosa, líneas vacías, sangría no creciente y sin restricción
  - Given un `proposal.md` con una línea de prosa intermedia, texto sin comillas invertidas, una línea vacía, falta de sangría, igual sangría que una sub-viñeta o la cabecera `Ninguna restricción`
  - When se invoca `_extract_path_list()`
  - Then detiene la lectura de continuaciones en el corte, devuelve `[]` ante `Ninguna restricción` y solo añade nuevos elementos si aparece una sub-viñeta (`- \`...\``) válida

- Escenario: Control de alcance y protección de contratos en líneas de continuación
  - Given un cambio que declara `src/a/**`, `src/b/**` y `tests/**` en `Rutas permitidas` y `contracts/a.md`, `contracts/b.md` en `Contratos de solo lectura` en líneas sangradas de continuación
  - When se ejecuta `rsdd review check-scope <id>`
  - Then acepta un archivo en `src/b/`, reporta `OUT-OF-SCOPE` para rutas fuera de las 3 declaradas y reporta `CONTRACT-READONLY` al modificar `contracts/b.md`
