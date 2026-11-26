# DELTA DE SPEC — Cambio 003-capas-contratos-y-flujos sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## ADDED (requisitos y RNF nuevos)

### [VER-R10] Conformidad por capa y comprobación de enlaces

Descripción: R-SDD define conformidad verificable por capa (`Core-Compliant`,
`Delivery-Compliant`, `Toolkit-Compliant`, `Runtime-Compliant`) mediante
contratos públicos y puertas deterministas, e incluye la comprobación automática
de enlaces relativos entre documentos Markdown (`--check-links`).

- Escenario: enlace relativo roto
  - Given un documento `.md` con enlace relativo a una ruta inexistente
  - When se ejecuta `rsdd_check.py --check-links`
  - Then reporta error indicando archivo y enlace roto

- Escenario: runtime conforme
  - Given un motor externo que ejecuta un cambio Nivel 2
  - When completa la ejecución respetando las puertas y emite `evidence.md`
  - Then pasa `rsdd_check.py --strict`
