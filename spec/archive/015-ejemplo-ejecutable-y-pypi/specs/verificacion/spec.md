# DELTA DE SPEC — Cambio 015-ejemplo-ejecutable-y-pypi sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R10] Conformidad por capa y comprobación de enlaces

Motivo del cambio: incorporar la verificación en CI de un ejemplo ejecutable completo con código, tests reales y evidencia conforme (`examples/todo-api/`).

Descripción: R-SDD define conformidad verificable por capa (`Core-Compliant`,
`Delivery-Compliant`, `Toolkit-Compliant`, `Runtime-Compliant`) mediante
contratos públicos y puertas deterministas, e incluye la comprobación automática
de enlaces relativos entre documentos Markdown (`--check-links`), la validación
previa al cierre (`close-check`), la verificación de ejemplos ejecutables con
código y tests reales, y su ejecución en CI.

- Escenario: enlace relativo roto
  - Given un documento `.md` con enlace relativo a una ruta inexistente
  - When se ejecuta `rsdd_check.py --check-links`
  - Then reporta error indicando archivo y enlace roto

- Escenario: runtime conforme
  - Given un motor externo que ejecuta un cambio Nivel 2
  - When completa la ejecución respetando las puertas y emite `evidence.md`
  - Then pasa `rsdd_check.py --strict`

- Escenario: verificación previa al cierre (`close-check`)
  - Given un cambio Nivel 2 en `spec/changes/<id>/` con tareas pendientes o `evidence.md` incompleto
  - When se ejecuta `close-check`
  - Then reporta error y bloquea el cierre

- Escenario: validación en CI mediante acción reutilizable
  - Given un repositorio con `/spec`
  - When ejecuta la acción de CI de Toolkit
  - Then delega en `rsdd_check.py` sin alterar las reglas de `Core`

- Escenario: CI aislado para packs opcionales
  - Given un pack opcional con su propio workflow de CI (por ejemplo `Studio`)
  - When se modifican archivos del pack
  - Then su workflow valida sus pruebas sin acoplar ni ralentizar el workflow de `Core`

- Escenario: ejemplo ejecutable completo verificado en CI
  - Given un ejemplo ejecutable con código, tests automatizados y `/spec` cerrado (`examples/todo-api/`)
  - When se ejecutan sus tests, `rsdd_check.py --strict --check-links`, `conformance` y `rsdd lint --strict`
  - Then todos terminan en verde demostrando trazabilidad completa de punta a punta
