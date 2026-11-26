#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-.}"
PROFILE="${2:-standard}"
FORCE="false"

if [[ "${3:-}" == "--force" || "${3:-}" == "-f" ]]; then
  FORCE="true"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TEMPLATE_DIR="$REPO_ROOT/templates"

if [[ ! -d "$TEMPLATE_DIR" ]]; then
  echo "No se encuentra el directorio de plantillas: $TEMPLATE_DIR" >&2
  exit 1
fi

case "$PROFILE" in
  minimal|standard|full) ;;
  *)
    echo "Perfil inválido: $PROFILE (usa minimal, standard o full)" >&2
    exit 1
    ;;
esac

mkdir -p "$TARGET"
TARGET_ROOT="$(cd "$TARGET" && pwd)"
SPEC_DIR="$TARGET_ROOT/spec"

copy_template() {
  local name="$1"
  local dest="$2"
  local dest_path="$TARGET_ROOT/$dest"
  mkdir -p "$(dirname "$dest_path")"

  if [[ -e "$dest_path" && "$FORCE" != "true" ]]; then
    echo "  ! Se omite (ya existe): $dest" >&2
    return
  fi

  cp "$TEMPLATE_DIR/$name" "$dest_path"
  echo "  + $dest"
}

write_file() {
  local dest="$1"
  local content="$2"
  local dest_path="$TARGET_ROOT/$dest"
  mkdir -p "$(dirname "$dest_path")"

  if [[ -e "$dest_path" && "$FORCE" != "true" ]]; then
    echo "  ! Se omite (ya existe): $dest" >&2
    return
  fi

  printf '%s\n' "$content" > "$dest_path"
  echo "  + $dest"
}

echo "Inicializando R-SDD en: $TARGET_ROOT (perfil: $PROFILE)"

mkdir -p "$SPEC_DIR/specs" "$SPEC_DIR/changes" "$SPEC_DIR/archive"

copy_template "constitution.md" "spec/CONSTITUTION.md"
copy_template "project.md" "spec/PROJECT.md"
copy_template "state.md" "spec/STATE.md"
copy_template "glossary.md" "spec/GLOSSARY.md"
copy_template "agents.md" "AGENTS.md"

write_file "spec/specs/README.md" '# Specs vivas

Crea una carpeta por dominio: `spec/specs/<dominio>/spec.md` y usa la plantilla
`templates/spec-viva.md` como base.

- Una spec viva describe el sistema **tal como es hoy**.
- Los requisitos llevan ID estable (`DOM-R01`, `DOM-NF01`).
- Cada requisito tiene al menos un escenario Given/When/Then.
- Al cerrar un cambio, fusiona aquí sus deltas.'

write_file "spec/changes/README.md" '# Cambios en curso

Cada cambio vive en `spec/changes/<NNN-slug>/` con:

- `proposal.md` (Nivel 1+)
- `tasks.md` (Nivel 1+)
- `log.md` (Nivel 1+)
- `design.md` (Nivel 2+)
- `specs/<dominio>/spec.md` (deltas, Nivel 2+)
- `evidence.md` (Nivel 2+)

Usa las plantillas de `templates/`. Al cerrar, fusiona los deltas, mueve la
carpeta a `spec/archive/` y actualiza `spec/STATE.md`.'

write_file "spec/archive/README.md" '# Archivo

Solo lectura. Contiene cambios cerrados (`MERGED`) y abandonados (`ABANDONED`),
con su `log.md` y, si aplica, su postmortem.

Nunca dejes cambios zombis en `spec/changes/`.'

if [[ "$PROFILE" != "minimal" ]]; then
  mkdir -p "$SPEC_DIR/decisions" "$SPEC_DIR/architecture" "$TARGET_ROOT/contracts"

  write_file "spec/architecture/README.md" '# Arquitectura

Visión de arquitectura, dominios, puertos, adaptadores y contratos entre módulos
(Nivel 2–3). Las decisiones relevantes se registran como ADRs en
`spec/decisions/`.'

  write_file "contracts/README.md" '# Contratos públicos compartidos

APIs, eventos y esquemas que otros servicios consumen. Un cambio aquí es Nivel 2
mínimo y requiere aprobación de los equipos consumidores, versionado y periodo de
convivencia.'
fi

if [[ "$PROFILE" == "full" ]]; then
  mkdir -p "$SPEC_DIR/product"
  copy_template "roadmap.md" "spec/ROADMAP.md"

  write_file "spec/product/README.md" '# Producto

Solo Nivel 3. Contiene el brief y el PRD: problema, usuarios, outcomes medibles,
riesgos, épicas y requisitos priorizados.'
fi

echo ""
echo "R-SDD inicializado."
echo ""
echo "Siguientes pasos:"
echo "  1. Rellena spec/CONSTITUTION.md, spec/PROJECT.md, spec/STATE.md y AGENTS.md."
echo "  2. Crea una spec viva por dominio en spec/specs/<dominio>/spec.md."
echo "  3. Clasifica el primer trabajo con los ejes A-E."
echo "  4. Ejecuta el primer cambio Nivel 2 (esqueleto andante), define las puertas en CI y completa evidence.md."
echo ""
echo "Validación:"
echo "  python scripts/rsdd_check.py --spec-dir \"$SPEC_DIR\""
